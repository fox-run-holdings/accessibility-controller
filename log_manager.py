"""
Assistive Log Manager - Handles accessibility execution logging and display
Provides assistive technology logging for people with disabilities.
"""

import tkinter as tk
from typing import Optional
from datetime import datetime


class LogManager:
    def __init__(self):
        self.log_text: Optional[tk.Text] = None
        self.sequence_start_time: Optional[float] = None
    
    def set_log_widget(self, log_text: tk.Text) -> None:
        """Set the assistive log text widget"""
        self.log_text = log_text
    
    def log(self, message: str) -> None:
        """Add a message to the assistive log"""
        if self.log_text:
            self.log_text.insert(tk.END, f"{message}\n")
            self.log_text.see(tk.END)
    
    def clear_log(self) -> None:
        """Clear the assistive log"""
        if self.log_text:
            self.log_text.delete(1.0, tk.END)
    
    def log_sequence_start(self) -> None:
        """Log assistive sequence start with timestamp"""
        self.sequence_start_time = datetime.now()
        self.log(f"Assistive sequence started at {self.sequence_start_time.strftime('%H:%M:%S')}")
    
    def log_sequence_stop(self) -> None:
        """Log assistive sequence stop with total time"""
        if self.sequence_start_time:
            total_time = (datetime.now() - self.sequence_start_time).total_seconds() * 1000
            self.log(f"[{total_time:.0f}ms] Assistive sequence stopped")
    
    def log_action_execution(self, action_type: str, elapsed_ms: float) -> None:
        """Log assistive action execution with timestamp"""
        self.log(f"[{elapsed_ms:.0f}ms] Executing assistive action: {action_type}")
    
    def log_delay(self, delay: float, is_randomized: bool = False, loop_number: Optional[int] = None) -> None:
        """Log assistive delay information"""
        if is_randomized:
            if loop_number:
                self.log(f"Assistive loop {loop_number}: Waiting {delay:.2f}s before next action (randomized)...")
            else:
                self.log(f"Waiting {delay:.2f}s before next assistive action (randomized)...")
        else:
            if loop_number:
                self.log(f"Assistive loop {loop_number}: Waiting {delay:.2f}s before next action...")
            else:
                self.log(f"Waiting {delay:.2f}s before next assistive action...")

