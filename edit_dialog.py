"""
Assistive Action Edit Dialog - Dialog for editing existing assistive actions
Provides assistive technology editing interface for people with disabilities.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui
from typing import Dict, Any, Optional


class EditActionDialog:
    def __init__(self, parent: tk.Tk, action: Dict[str, Any]):
        self.parent = parent
        self.action = action.copy()  # Work with a copy
        self.result: Optional[Dict[str, Any]] = None
        
        # Create assistive dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Edit Assistive Action")
        self.dialog.geometry("1000x800")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center the assistive dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        self.setup_ui()
        self.load_action_data()
        
        # Wait for assistive dialog to close
        self.dialog.wait_window()
    
    def setup_ui(self) -> None:
        """Setup the assistive dialog UI"""
        # Main frame
        main_frame = ttk.Frame(self.dialog, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.dialog.columnconfigure(0, weight=1)
        self.dialog.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Assistive action type selection
        ttk.Label(main_frame, text="Assistive Action Type:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.action_type = tk.StringVar(value=self.action["type"])
        action_type_combo = ttk.Combobox(main_frame, textvariable=self.action_type, 
                                        values=["click", "keyboard", "key_combo", "delay"], state="readonly")
        action_type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        action_type_combo.bind("<<ComboboxSelected>>", self.on_action_type_change)
        
        # Assistive action parameters frame
        self.params_frame = ttk.Frame(main_frame)
        self.params_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        self.params_frame.columnconfigure(1, weight=1)
        
        # Setup assistive parameter frames
        self._setup_click_params()
        self._setup_keyboard_params()
        self._setup_key_combo_params()
        self._setup_delay_params()
        
        # Accessibility randomization options
        random_frame = ttk.Frame(main_frame)
        random_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.randomize_time = tk.BooleanVar()
        ttk.Checkbutton(random_frame, text="Randomize time between assistive actions", 
                       variable=self.randomize_time).grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(random_frame, text="Min delay (seconds):").grid(row=0, column=1, sticky=tk.W, padx=(20, 5))
        self.min_delay = tk.StringVar(value="0.5")
        ttk.Entry(random_frame, textvariable=self.min_delay, width=8).grid(row=0, column=2, padx=(0, 10))
        
        ttk.Label(random_frame, text="Max delay (seconds):").grid(row=0, column=3, sticky=tk.W, padx=(0, 5))
        self.max_delay = tk.StringVar(value="2.0")
        ttk.Entry(random_frame, textvariable=self.max_delay, width=8).grid(row=0, column=4, padx=(0, 10))
        
        # Assistive buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(20, 0))
        
        ttk.Button(button_frame, text="Save Assistive Action", command=self.save_action).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).grid(row=0, column=1, padx=(0, 10))
        
        # Initialize assistive UI
        self.on_action_type_change()
    
    def _setup_click_params(self) -> None:
        """Setup assistive click action parameters"""
        self.click_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.click_frame, text="Assistive Click Type:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.click_type = tk.StringVar(value="left")
        click_type_combo = ttk.Combobox(self.click_frame, textvariable=self.click_type, 
                                       values=["left", "right", "middle"], state="readonly", width=10)
        click_type_combo.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(self.click_frame, text="X Position:").grid(row=0, column=2, sticky=tk.W, padx=(20, 10))
        self.click_x = tk.StringVar()
        ttk.Entry(self.click_frame, textvariable=self.click_x, width=8).grid(row=0, column=3, padx=(0, 10))
        
        ttk.Label(self.click_frame, text="Y Position:").grid(row=0, column=4, sticky=tk.W, padx=(0, 10))
        self.click_y = tk.StringVar()
        ttk.Entry(self.click_frame, textvariable=self.click_y, width=8).grid(row=0, column=5, padx=(0, 10))
        
        # Get current position button for accessibility
        ttk.Button(self.click_frame, text="Get Current Assistive Position", 
                  command=self.get_current_position).grid(row=0, column=6, padx=(10, 0))
    
    def _setup_keyboard_params(self) -> None:
        """Setup assistive keyboard action parameters"""
        self.keyboard_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.keyboard_frame, text="Assistive Key:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.key_input = tk.StringVar()
        ttk.Entry(self.keyboard_frame, textvariable=self.key_input, width=15).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
    
    def _setup_key_combo_params(self) -> None:
        """Setup assistive key combo action parameters"""
        self.key_combo_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.key_combo_frame, text="Assistive Key 1:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.key_combo_1 = tk.StringVar()
        ttk.Entry(self.key_combo_frame, textvariable=self.key_combo_1, width=10).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(self.key_combo_frame, text="Assistive Key 2:").grid(row=0, column=2, sticky=tk.W, padx=(10, 10))
        self.key_combo_2 = tk.StringVar()
        ttk.Entry(self.key_combo_frame, textvariable=self.key_combo_2, width=10).grid(row=0, column=3, sticky=tk.W, padx=(0, 10))
    
    def _setup_delay_params(self) -> None:
        """Setup assistive delay action parameters"""
        self.delay_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.delay_frame, text="Assistive Delay Duration (seconds):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.delay_duration = tk.StringVar(value="1.0")
        ttk.Entry(self.delay_frame, textvariable=self.delay_duration, width=10).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
    
    def on_action_type_change(self, event=None) -> None:
        """Handle assistive action type change"""
        # Hide all assistive parameter frames
        self.click_frame.grid_remove()
        self.keyboard_frame.grid_remove()
        self.key_combo_frame.grid_remove()
        self.delay_frame.grid_remove()
        
        # Show appropriate frame based on assistive selection
        action_type = self.action_type.get()
        if action_type == "click":
            self.click_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        elif action_type == "keyboard":
            self.keyboard_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        elif action_type == "key_combo":
            self.key_combo_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        elif action_type == "delay":
            self.delay_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
    
    def get_current_position(self) -> None:
        """Get current assistive cursor position and fill in the click coordinates"""
        try:
            x, y = pyautogui.position()
            self.click_x.set(str(x))
            self.click_y.set(str(y))
        except Exception as e:
            messagebox.showerror("Accessibility Error", f"Could not get current assistive position: {e}")
    
    def load_action_data(self) -> None:
        """Load the assistive action data into the UI fields"""
        # Set assistive action type
        self.action_type.set(self.action["type"])
        
        # Set accessibility randomization settings
        self.randomize_time.set(self.action.get("randomize", False))
        if self.action.get("randomize"):
            self.min_delay.set(str(self.action.get("min_delay", 0.5)))
            self.max_delay.set(str(self.action.get("max_delay", 2.0)))
        
        # Set assistive action-specific data
        if self.action["type"] == "click":
            self.click_type.set(self.action.get("click_type", "left"))
            self.click_x.set(str(self.action.get("x", "")))
            self.click_y.set(str(self.action.get("y", "")))
        elif self.action["type"] == "keyboard":
            self.key_input.set(self.action.get("key", ""))
        elif self.action["type"] == "key_combo":
            self.key_combo_1.set(self.action.get("key1", ""))
            self.key_combo_2.set(self.action.get("key2", ""))
        elif self.action["type"] == "delay":
            self.delay_duration.set(str(self.action.get("duration", 1.0)))
        
        # Update assistive UI to show correct frame
        self.on_action_type_change()
    
    def save_action(self) -> None:
        """Save the edited assistive action"""
        try:
            action_type = self.action_type.get()
            action = {"type": action_type, "randomize": self.randomize_time.get()}
            
            if self.randomize_time.get():
                try:
                    min_delay = float(self.min_delay.get())
                    max_delay = float(self.max_delay.get())
                    if min_delay > max_delay:
                        messagebox.showerror("Accessibility Error", "Min delay cannot be greater than max delay")
                        return
                    action["min_delay"] = min_delay
                    action["max_delay"] = max_delay
                except ValueError:
                    messagebox.showerror("Accessibility Error", "Please enter valid numbers for assistive delays")
                    return
            
            if action_type == "click":
                try:
                    x = int(self.click_x.get())
                    y = int(self.click_y.get())
                    action.update({
                        "click_type": self.click_type.get(),
                        "x": x,
                        "y": y
                    })
                except ValueError:
                    messagebox.showerror("Accessibility Error", "Please enter valid coordinates for assistive technology")
                    return
                    
            elif action_type == "keyboard":
                key = self.key_input.get().strip()
                if not key:
                    messagebox.showerror("Accessibility Error", "Please enter an assistive key")
                    return
                action["key"] = key
                
            elif action_type == "key_combo":
                key1 = self.key_combo_1.get().strip()
                key2 = self.key_combo_2.get().strip()
                if not key1 or not key2:
                    messagebox.showerror("Accessibility Error", "Please enter both assistive keys")
                    return
                action["key1"] = key1
                action["key2"] = key2
                
            elif action_type == "delay":
                try:
                    duration = float(self.delay_duration.get())
                    if duration < 0:
                        messagebox.showerror("Accessibility Error", "Assistive delay duration cannot be negative")
                        return
                    action["duration"] = duration
                except ValueError:
                    messagebox.showerror("Accessibility Error", "Please enter a valid number for assistive delay duration")
                    return
            
            self.result = action
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Accessibility Error", f"Failed to save assistive action: {e}")
    
    def cancel(self) -> None:
        """Cancel editing and close assistive dialog"""
        self.dialog.destroy()
