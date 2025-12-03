import tkinter as tk
from tkinter import messagebox

def show_error(title: str, message: str):
    messagebox.showerror(title, message)

def show_connection_lost():
    show_error("Connection Lost", "Lost communication with the instrument. Please check cables and try to reconnect.")
