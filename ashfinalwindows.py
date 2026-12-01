"""
Ashton Rector

Section for information about windows + how the user interacts with them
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

  class User:
    def __init__(self, current_window: Window):
        current_window = None

    def swap_window(self, window_to_go):
        self.current_window = window_to_go


