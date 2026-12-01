"""
Ashton Rector

Section for information about windows
"""

import tkinter as tk

# TODO create a function to link and swap windows? like a map?
class Window:
    """
    Window is a class representing the windows to display the program

    Attributes:
        background: The background image for the current window

    Methods:
    """
    def __init__(self):
        self.background = ""
        self.buttons = []
        self.connected_windows = []

    def connect_window(self, window_to_connect):
        self.connected_windows.append(window_to_connect)

    def window_swap(self, window_to_go):
        pass

