import tkinter as tk
from tkinter import ttk
from typing import Callable

class SingleChannelControl(ttk.LabelFrame):
    def __init__(self, parent, channel_name: str, 
                 on_set_voltage: Callable[[float], None],
                 on_set_current: Callable[[float], None]):
        super().__init__(parent, text=channel_name, padding="5")
        self.on_set_voltage = on_set_voltage
        self.on_set_current = on_set_current
        
        self.setup_ui()

    def setup_ui(self):
        # Voltage
        ttk.Label(self, text="Voltage (V):").grid(row=0, column=0, padx=5)
        self.volt_entry = ttk.Entry(self, width=10)
        self.volt_entry.grid(row=0, column=1, padx=5)
        ttk.Button(self, text="Set", command=self._set_voltage).grid(row=0, column=2, padx=5)
        
        self.meas_volt_label = ttk.Label(self, text="0.000 V", relief=tk.SUNKEN, width=10, anchor=tk.E)
        self.meas_volt_label.grid(row=0, column=3, padx=5)

        # Current
        ttk.Label(self, text="Current (A):").grid(row=1, column=0, padx=5)
        self.curr_entry = ttk.Entry(self, width=10)
        self.curr_entry.grid(row=1, column=1, padx=5)
        ttk.Button(self, text="Set", command=self._set_current).grid(row=1, column=2, padx=5)
        
        self.meas_curr_label = ttk.Label(self, text="0.000 A", relief=tk.SUNKEN, width=10, anchor=tk.E)
        self.meas_curr_label.grid(row=1, column=3, padx=5)

    def _set_voltage(self):
        try:
            val = float(self.volt_entry.get())
            self.on_set_voltage(val)
        except ValueError:
            pass # TODO: Handle invalid input

    def _set_current(self):
        try:
            val = float(self.curr_entry.get())
            self.on_set_current(val)
        except ValueError:
            pass

    def update_readings(self, voltage: float, current: float):
        self.meas_volt_label.config(text=f"{voltage:.3f} V")
        self.meas_curr_label.config(text=f"{current:.3f} A")
