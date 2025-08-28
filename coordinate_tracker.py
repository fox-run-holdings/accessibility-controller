"""
Assistive Coordinate Tracker - Handles real-time mouse coordinate tracking for accessibility
Provides assistive technology features for people with visual and motor disabilities.
"""

import time
import threading
import tkinter as tk
import pyautogui
from typing import Optional


class CoordinateTracker:
    def __init__(self, app: tk.Tk):
        self.app = app
        self.mouse_coords_var = tk.StringVar(value="Assistive Cursor: (0, 0)")
        self.coord_thread: Optional[threading.Thread] = None
        self.tracking_coords = True
    
    def start_tracking(self) -> None:
        """Start the assistive mouse coordinate tracking thread"""
        self.coord_thread = threading.Thread(target=self._track_mouse_coordinates, daemon=True)
        self.coord_thread.start()
    
    def stop_tracking(self) -> None:
        """Stop the assistive mouse coordinate tracking"""
        self.tracking_coords = False
        if self.coord_thread and self.coord_thread.is_alive():
            self.coord_thread.join(timeout=1.0)
    
    def _track_mouse_coordinates(self) -> None:
        """Continuously track mouse coordinates for assistive technology"""
        while self.tracking_coords:
            try:
                x, y = pyautogui.position()
                # Update the coordinate display in the main thread for accessibility
                self.app.after(0, lambda: self.mouse_coords_var.set(f"Assistive Cursor: ({x}, {y})"))
                time.sleep(0.1)  # Update 10 times per second for accessibility assistance
            except Exception:
                # If there's an error getting coordinates, just continue for accessibility
                time.sleep(0.1)
    
    def get_coords_var(self) -> tk.StringVar:
        """Get the assistive coordinate display variable"""
        return self.mouse_coords_var
    
    def get_current_position(self) -> tuple[int, int]:
        """Get current mouse position for assistive technology"""
        return pyautogui.position()
