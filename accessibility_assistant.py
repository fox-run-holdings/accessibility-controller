"""
Accessibility Assistant - Main Application Class
Handles assistive technology features for people with disabilities.
Provides automation tools to enhance computer accessibility and independence.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import time
import threading
import random
from typing import List, Dict, Any
import pyautogui
import keyboard
from datetime import datetime

from ui_components import UIManager
from action_executor import ActionExecutor
from sequence_manager import SequenceManager
from mouse_controller import MouseController
from coordinate_tracker import CoordinateTracker
from log_manager import LogManager


class AccessibilityAssistant:
    def __init__(self):
        self.app = tk.Tk()
        self.app.title("Accessibility Assistant - Assistive Technology Tool")
        self.app.geometry("1600x1200")
        
        # Configure pyautogui for accessibility features
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
        
        # Initialize assistive technology components
        self.sequence_manager = SequenceManager()
        self.mouse_controller = MouseController()
        self.coordinate_tracker = CoordinateTracker(self.app)
        self.log_manager = LogManager()
        self.action_executor = ActionExecutor(self.mouse_controller, self.log_manager)
        
        # Initialize accessibility interface
        self.ui_manager = UIManager(
            self.app, 
            self.sequence_manager, 
            self.action_executor, 
            self.coordinate_tracker,
            self.log_manager
        )
        
        # Start coordinate tracking for accessibility assistance
        self.coordinate_tracker.start_tracking()
        
    def run(self):
        """Start the accessibility assistant"""
        # Set up cleanup when window is closed
        self.app.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.app.mainloop()
    
    def on_closing(self):
        """Clean up resources when closing the accessibility assistant"""
        self.coordinate_tracker.stop_tracking()
        self.app.destroy()
