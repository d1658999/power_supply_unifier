import tkinter as tk
import logging
from src.psu_unifier.utils.logger import setup_logging
from src.psu_unifier.gui.main_window import MainWindow

def main():
    setup_logging()
    logging.info("Starting GPIB Power Supply Control GUI")
    
    root = tk.Tk()
    root.title("GPIB Power Supply Controller")
    root.geometry("800x600")
    
    app = MainWindow(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()