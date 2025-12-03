import tkinter as tk
from tkinter import ttk, messagebox
import logging
import queue
import threading
from src.psu_unifier.services.connection_manager import ConnectionManager
from src.psu_unifier.models.entities import DeviceModel
from src.psu_unifier.gui.components.single_channel import SingleChannelControl
from src.psu_unifier.services.polling import PollingService

class MainWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.logger = logging.getLogger(__name__)
        self.connection_manager = ConnectionManager()
        self.channel_controls = {} # channel_id -> SingleChannelControl
        self.polling_service = None
        
        self.setup_ui()
        
        # Setup Polling
        self.polling_queue = queue.Queue()
        self.polling_service = PollingService(
            driver_provider=lambda: self.connection_manager._driver,
            update_callback=self.polling_queue.put
        )
        self.root.after(100, self._process_polling_queue)

    def setup_ui(self):
        """Initialize the user interface."""
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuration Frame
        self.config_frame = ttk.LabelFrame(self.main_frame, text="Connection", padding="5")
        self.config_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)
        
        # Controls Frame
        self.controls_frame = ttk.LabelFrame(self.main_frame, text="Controls", padding="5")
        self.controls_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Status Bar
        self.status_var = tk.StringVar(value="Ready")
        self.status_bar = ttk.Label(self.main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)

        self.setup_config_ui()

    def setup_config_ui(self):
        """Setup connection controls."""
        ttk.Label(self.config_frame, text="Model:").grid(row=0, column=0, padx=5)
        
        self.model_var = tk.StringVar()
        models = [m.value for m in DeviceModel]
        self.model_combo = ttk.Combobox(self.config_frame, textvariable=self.model_var, values=models, state="readonly")
        self.model_combo.grid(row=0, column=1, padx=5)
        self.model_combo.current(0)
        
        # Removed Address Entry for Auto-Connect logic
        
        self.connect_btn = ttk.Button(self.config_frame, text="Connect", command=self.toggle_connection)
        self.connect_btn.grid(row=0, column=2, padx=5)
        
        self.output_btn = ttk.Button(self.config_frame, text="Output ON", command=self.toggle_output, state=tk.DISABLED)
        self.output_btn.grid(row=0, column=3, padx=5)

    def toggle_connection(self):
        if self.connection_manager._driver:
            # Disconnect
            self.polling_service.stop()
            self.connection_manager.disconnect()
            self.connect_btn.config(text="Connect")
            self.output_btn.config(state=tk.DISABLED, text="Output ON")
            self.clear_controls()
            self.status_var.set("Disconnected")
        else:
            # Connect (Auto)
            model_str = self.model_var.get()
            
            # Run connection in a thread to avoid freezing UI during scan
            self.status_var.set("Scanning...")
            self.connect_btn.config(state=tk.DISABLED)
            threading.Thread(target=self._async_connect, args=(model_str,), daemon=True).start()

    def _async_connect(self, model_str):
        try:
            model = DeviceModel(model_str)
            driver = self.connection_manager.find_and_connect(model)
            
            # Update UI on main thread
            self.root.after(0, lambda: self._on_connect_success(model_str, driver))
        except Exception as e:
            self.root.after(0, lambda: self._on_connect_error(str(e)))

    def _on_connect_success(self, model_str, driver):
        self.status_var.set(f"Connected to {model_str}")
        self.connect_btn.config(text="Disconnect", state=tk.NORMAL)
        self.output_btn.config(state=tk.NORMAL)
        self.create_controls(driver)
        self.polling_service.start()

    def _on_connect_error(self, error_msg):
        messagebox.showerror("Connection Error", error_msg)
        self.status_var.set("Connection Failed")
        self.connect_btn.config(state=tk.NORMAL)

    def create_controls(self, driver):
        self.clear_controls()
        channels = driver.get_channels()
        for idx, ch in enumerate(channels):
            comp = SingleChannelControl(
                self.controls_frame, 
                channel_name=ch.name,
                on_set_voltage=lambda v, cid=ch.id: driver.set_voltage(cid, v),
                on_set_current=lambda c, cid=ch.id: driver.set_current(cid, c)
            )
            comp.grid(row=idx, column=0, sticky=(tk.W, tk.E), pady=2)
            self.channel_controls[ch.id] = comp

    def clear_controls(self):
        for widget in self.controls_frame.winfo_children():
            widget.destroy()
        self.channel_controls.clear()

    def toggle_output(self):
        driver = self.connection_manager._driver
        if driver:
            if self.output_btn.cget("text") == "Output ON":
                driver.set_output_enable(True)
                self.output_btn.config(text="Output OFF")
            else:
                driver.set_output_enable(False)
                self.output_btn.config(text="Output ON")

    def _process_polling_queue(self):
        try:
            while True:
                data = self.polling_queue.get_nowait()
                for cid, measurements in data.items():
                    if cid in self.channel_controls:
                        self.channel_controls[cid].update_readings(
                            measurements.get("voltage", 0.0),
                            measurements.get("current", 0.0)
                        )
        except queue.Empty:
            pass
        finally:
            self.root.after(500, self._process_polling_queue)
