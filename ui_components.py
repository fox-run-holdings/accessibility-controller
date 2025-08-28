"""
Assistive UI Components - Handles all accessibility interface elements and user interactions
Provides assistive technology interface for people with disabilities.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, Any, List, Optional

from sequence_manager import SequenceManager
from action_executor import ActionExecutor
from coordinate_tracker import CoordinateTracker
from log_manager import LogManager
from edit_dialog import EditActionDialog


class UIManager:
    def __init__(self, app: tk.Tk, sequence_manager: SequenceManager, 
                 action_executor: ActionExecutor, coordinate_tracker: CoordinateTracker,
                 log_manager: LogManager):
        self.app = app
        self.sequence_manager = sequence_manager
        self.action_executor = action_executor
        self.coordinate_tracker = coordinate_tracker
        self.log_manager = log_manager
        
        # Accessibility interface variables
        self.status_var = tk.StringVar(value="Accessibility Assistant Ready")
        self.loop_sequence = tk.BooleanVar()
        self.loop_count = tk.StringVar(value="1")
        self.click_variation_enabled = tk.BooleanVar()
        self.click_variation_pixels = tk.StringVar(value="3")
        self.click_variation_base = tk.StringVar(value="target")
        
        # Assistive action creation variables
        self.action_type = tk.StringVar(value="click")
        self.click_type = tk.StringVar(value="left")
        self.click_x = tk.StringVar()
        self.click_y = tk.StringVar()
        self.key_input = tk.StringVar()
        self.key_combo_1 = tk.StringVar()
        self.key_combo_2 = tk.StringVar()
        self.delay_duration = tk.StringVar(value="1.0")
        self.randomize_time = tk.BooleanVar()
        self.min_delay = tk.StringVar(value="0.5")
        self.max_delay = tk.StringVar(value="2.0")
        
        # Accessibility interface widgets
        self.actions_listbox: Optional[tk.Listbox] = None
        self.log_text: Optional[tk.Text] = None
        
        self.setup_ui()
    
    def setup_ui(self) -> None:
        """Setup the accessibility interface"""
        # Main frame
        main_frame = ttk.Frame(self.app, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.app.columnconfigure(0, weight=1)
        self.app.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Setup accessibility interface sections
        self._setup_title_section(main_frame)
        self._setup_accessibility_settings(main_frame)
        self._setup_assistive_action_creation(main_frame)
        self._setup_assistive_action_list(main_frame)
        self._setup_control_buttons(main_frame)
        self._setup_status_and_log(main_frame)
        
        # Initialize accessibility interface
        self._on_action_type_change()
    
    def _setup_title_section(self, parent: ttk.Frame) -> None:
        """Setup title and assistive cursor coordinates section"""
        title_frame = ttk.Frame(parent)
        title_frame.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        title_frame.columnconfigure(0, weight=1)
        
        title_label = ttk.Label(title_frame, text="Accessibility Assistant - Assistive Technology Tool", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        # Assistive cursor coordinates display
        coords_label = ttk.Label(title_frame, textvariable=self.coordinate_tracker.get_coords_var(), 
                                font=("Arial", 10), foreground="blue")
        coords_label.grid(row=0, column=1, sticky=tk.E, padx=(20, 0))
    
    def _setup_accessibility_settings(self, parent: ttk.Frame) -> None:
        """Setup accessibility settings section"""
        settings_frame = ttk.LabelFrame(parent, text="Accessibility Settings", padding="10")
        settings_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        settings_frame.columnconfigure(1, weight=1)
        
        # Loop options for accessibility assistance
        ttk.Checkbutton(settings_frame, text="Loop entire assistive sequence", 
                       variable=self.loop_sequence).grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(settings_frame, text="Number of assistive loops:").grid(row=0, column=1, sticky=tk.W, padx=(20, 5))
        ttk.Entry(settings_frame, textvariable=self.loop_count, width=8).grid(row=0, column=2, padx=(0, 10))
        
        ttk.Label(settings_frame, text="(0 = infinite accessibility assistance)").grid(row=0, column=3, sticky=tk.W, padx=(5, 0))
        
        # Assistive click variation settings
        ttk.Checkbutton(settings_frame, text="Enable assistive click variation", 
                       variable=self.click_variation_enabled).grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        
        ttk.Label(settings_frame, text="Max pixel variation for accessibility:").grid(row=1, column=1, sticky=tk.W, padx=(20, 5), pady=(10, 0))
        ttk.Entry(settings_frame, textvariable=self.click_variation_pixels, width=5).grid(row=1, column=2, padx=(0, 10), pady=(10, 0))
        
        ttk.Label(settings_frame, text="Variation base for accessibility:").grid(row=1, column=3, sticky=tk.W, padx=(10, 5), pady=(10, 0))
        variation_base_combo = ttk.Combobox(settings_frame, textvariable=self.click_variation_base, 
                                           values=["target", "current"], state="readonly", width=8)
        variation_base_combo.grid(row=1, column=4, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        
        ttk.Label(settings_frame, text="(target = assistive click position, current = cursor position)").grid(row=1, column=5, sticky=tk.W, padx=(10, 0), pady=(10, 0))
    
    def _setup_assistive_action_creation(self, parent: ttk.Frame) -> None:
        """Setup assistive action creation section"""
        action_frame = ttk.LabelFrame(parent, text="Add Assistive Action", padding="10")
        action_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        action_frame.columnconfigure(1, weight=1)
        
        # Assistive action type selection
        ttk.Label(action_frame, text="Assistive Action Type:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        action_type_combo = ttk.Combobox(action_frame, textvariable=self.action_type, 
                                        values=["click", "keyboard", "key_combo", "delay"], state="readonly")
        action_type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        action_type_combo.bind("<<ComboboxSelected>>", self._on_action_type_change)
        
        # Assistive action parameters frame
        self.params_frame = ttk.Frame(action_frame)
        self.params_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        self.params_frame.columnconfigure(1, weight=1)
        
        # Setup assistive parameter frames
        self._setup_click_params()
        self._setup_keyboard_params()
        self._setup_key_combo_params()
        self._setup_delay_params()
        
        # Accessibility randomization options
        random_frame = ttk.Frame(action_frame)
        random_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Checkbutton(random_frame, text="Randomize time between assistive actions", 
                       variable=self.randomize_time).grid(row=0, column=0, sticky=tk.W)
        
        ttk.Label(random_frame, text="Min delay (seconds):").grid(row=0, column=1, sticky=tk.W, padx=(20, 5))
        ttk.Entry(random_frame, textvariable=self.min_delay, width=8).grid(row=0, column=2, padx=(0, 10))
        
        ttk.Label(random_frame, text="Max delay (seconds):").grid(row=0, column=3, sticky=tk.W, padx=(0, 5))
        ttk.Entry(random_frame, textvariable=self.max_delay, width=8).grid(row=0, column=4, padx=(0, 10))
        
        # Add assistive action button
        ttk.Button(action_frame, text="Add Assistive Action", command=self._add_action).grid(row=3, column=0, columnspan=2, pady=(10, 0))
    
    def _setup_click_params(self) -> None:
        """Setup assistive click action parameters"""
        self.click_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.click_frame, text="Assistive Click Type:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        click_type_combo = ttk.Combobox(self.click_frame, textvariable=self.click_type, 
                                       values=["left", "right", "middle"], state="readonly", width=10)
        click_type_combo.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(self.click_frame, text="X Position:").grid(row=0, column=2, sticky=tk.W, padx=(20, 10))
        ttk.Entry(self.click_frame, textvariable=self.click_x, width=8).grid(row=0, column=3, padx=(0, 10))
        
        ttk.Label(self.click_frame, text="Y Position:").grid(row=0, column=4, sticky=tk.W, padx=(0, 10))
        ttk.Entry(self.click_frame, textvariable=self.click_y, width=8).grid(row=0, column=5, padx=(0, 10))
        
        # Get current position button for accessibility
        ttk.Button(self.click_frame, text="Get Current Assistive Position", 
                  command=self._get_current_position).grid(row=0, column=6, padx=(10, 0))
    
    def _setup_keyboard_params(self) -> None:
        """Setup assistive keyboard action parameters"""
        self.keyboard_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.keyboard_frame, text="Assistive Key:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Entry(self.keyboard_frame, textvariable=self.key_input, width=15).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
    
    def _setup_key_combo_params(self) -> None:
        """Setup assistive key combo action parameters"""
        self.key_combo_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.key_combo_frame, text="Assistive Key 1:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Entry(self.key_combo_frame, textvariable=self.key_combo_1, width=10).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(self.key_combo_frame, text="Assistive Key 2:").grid(row=0, column=2, sticky=tk.W, padx=(10, 10))
        ttk.Entry(self.key_combo_frame, textvariable=self.key_combo_2, width=10).grid(row=0, column=3, sticky=tk.W, padx=(0, 10))
    
    def _setup_delay_params(self) -> None:
        """Setup assistive delay action parameters"""
        self.delay_frame = ttk.Frame(self.params_frame)
        ttk.Label(self.delay_frame, text="Assistive Delay Duration (seconds):").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Entry(self.delay_frame, textvariable=self.delay_duration, width=10).grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
    
    def _setup_assistive_action_list(self, parent: ttk.Frame) -> None:
        """Setup assistive action list section"""
        list_frame = ttk.LabelFrame(parent, text="Assistive Action Sequence", padding="10")
        list_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        parent.rowconfigure(3, weight=1)
        
        # Assistive actions listbox with scrollbar
        listbox_frame = ttk.Frame(list_frame)
        listbox_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        listbox_frame.columnconfigure(0, weight=1)
        listbox_frame.rowconfigure(0, weight=1)
        
        self.actions_listbox = tk.Listbox(listbox_frame, height=10)
        self.actions_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.actions_listbox.bind("<Double-Button-1>", self._edit_action)
        
        scrollbar = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL, command=self.actions_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.actions_listbox.configure(yscrollcommand=scrollbar.set)
        
        # Assistive action list buttons
        list_buttons_frame = ttk.Frame(list_frame)
        list_buttons_frame.grid(row=1, column=0, pady=(10, 0))
        
        ttk.Button(list_buttons_frame, text="Edit Selected Assistive Action", command=self._edit_action).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(list_buttons_frame, text="Remove Selected Assistive Action", command=self._remove_action).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(list_buttons_frame, text="Clear All Assistive Actions", command=self._clear_actions).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(list_buttons_frame, text="Move Assistive Action Up", command=self._move_action_up).grid(row=0, column=3, padx=(0, 10))
        ttk.Button(list_buttons_frame, text="Move Assistive Action Down", command=self._move_action_down).grid(row=0, column=4, padx=(0, 10))
    
    def _setup_control_buttons(self, parent: ttk.Frame) -> None:
        """Setup accessibility control buttons section"""
        control_frame = ttk.Frame(parent)
        control_frame.grid(row=4, column=0, columnspan=3, pady=(20, 0))
        
        ttk.Button(control_frame, text="Start Assistive Sequence", command=self._start_sequence, 
                  style="Accent.TButton").grid(row=0, column=0, padx=(0, 10))
        ttk.Button(control_frame, text="Stop Assistive Sequence", command=self._stop_sequence).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(control_frame, text="Save Assistive Sequence", command=self._save_sequence).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(control_frame, text="Load Assistive Sequence", command=self._load_sequence).grid(row=0, column=3, padx=(0, 10))
    
    def _setup_status_and_log(self, parent: ttk.Frame) -> None:
        """Setup accessibility status bar and log section"""
        # Accessibility status bar
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Assistive log display
        log_frame = ttk.LabelFrame(parent, text="Assistive Technology Log", padding="5")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        parent.rowconfigure(6, weight=1)
        
        # Assistive log text widget with scrollbar
        log_text_frame = ttk.Frame(log_frame)
        log_text_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_text_frame.columnconfigure(0, weight=1)
        log_text_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(log_text_frame, height=8, wrap=tk.WORD, font=("Consolas", 9))
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        log_scrollbar = ttk.Scrollbar(log_text_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        # Clear assistive log button
        ttk.Button(log_frame, text="Clear Assistive Log", command=self._clear_log).grid(row=1, column=0, pady=(5, 0))
        
        # Set assistive log widget in log manager
        self.log_manager.set_log_widget(self.log_text)
    
    def _on_action_type_change(self, event=None) -> None:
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
    
    def _get_current_position(self) -> None:
        """Get current assistive cursor position and fill in the click coordinates"""
        try:
            x, y = self.coordinate_tracker.get_current_position()
            self.click_x.set(str(x))
            self.click_y.set(str(y))
            self.status_var.set(f"Current assistive position: ({x}, {y})")
        except Exception as e:
            messagebox.showerror("Accessibility Error", f"Could not get current assistive position: {e}")
    
    def _add_action(self) -> None:
        """Add a new assistive action to the sequence"""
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
                        "y": y,
                        "variation_enabled": self.click_variation_enabled.get(),
                        "variation_pixels": int(self.click_variation_pixels.get()),
                        "variation_base": self.click_variation_base.get()
                    })
                except ValueError:
                    messagebox.showerror("Accessibility Error", "Please enter valid coordinates or variation pixels for assistive technology")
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
            
            if self.sequence_manager.add_action(action):
                self._update_actions_display()
                self.status_var.set(f"Added assistive {action_type} action")
            
        except Exception as e:
            messagebox.showerror("Accessibility Error", f"Failed to add assistive action: {e}")
    
    def _update_actions_display(self) -> None:
        """Update the assistive actions listbox display"""
        self.actions_listbox.delete(0, tk.END)
        for i, action in enumerate(self.sequence_manager.get_actions(), 1):
            if action["type"] == "click":
                text = f"{i}. Assistive {action['click_type']} click at ({action['x']}, {action['y']})"
                if action.get("variation_enabled"):
                    text += f" [Accessibility variation: ±{action.get('variation_pixels', 3)}px from {action.get('variation_base', 'target')}]"
            elif action["type"] == "keyboard":
                text = f"{i}. Press assistive key '{action['key']}'"
            elif action["type"] == "key_combo":
                text = f"{i}. Press assistive combo '{action['key1']}' + '{action['key2']}'"
            elif action["type"] == "delay":
                text = f"{i}. Assistive delay for {action['duration']} seconds"
            
            if action.get("randomize"):
                text += f" [Random: {action['min_delay']}-{action['max_delay']}s]"
            
            self.actions_listbox.insert(tk.END, text)
    
    def _remove_action(self) -> None:
        """Remove selected assistive action from the sequence"""
        selection = self.actions_listbox.curselection()
        if selection:
            index = selection[0]
            if self.sequence_manager.remove_action(index):
                self._update_actions_display()
                self.status_var.set("Assistive action removed")
        else:
            messagebox.showwarning("Accessibility Warning", "Please select an assistive action to remove")
    
    def _clear_actions(self) -> None:
        """Clear all assistive actions from the sequence"""
        if self.sequence_manager.has_actions():
            if messagebox.askyesno("Accessibility Confirm", "Are you sure you want to clear all assistive actions?"):
                if self.sequence_manager.clear_actions():
                    self._update_actions_display()
                    self.status_var.set("All assistive actions cleared")
        else:
            messagebox.showinfo("Accessibility Info", "No assistive actions to clear")
    
    def _move_action_up(self) -> None:
        """Move selected assistive action up in the sequence"""
        selection = self.actions_listbox.curselection()
        if selection and selection[0] > 0:
            index = selection[0]
            if self.sequence_manager.move_action_up(index):
                self._update_actions_display()
                self.actions_listbox.selection_set(index-1)
                self.status_var.set("Assistive action moved up")
    
    def _move_action_down(self) -> None:
        """Move selected assistive action down in the sequence"""
        selection = self.actions_listbox.curselection()
        if selection and selection[0] < self.sequence_manager.get_action_count() - 1:
            index = selection[0]
            if self.sequence_manager.move_action_down(index):
                self._update_actions_display()
                self.actions_listbox.selection_set(index+1)
                self.status_var.set("Assistive action moved down")
    
    def _edit_action(self, event=None) -> None:
        """Edit the selected assistive action"""
        selection = self.actions_listbox.curselection()
        if not selection:
            messagebox.showwarning("Accessibility Warning", "Please select an assistive action to edit")
            return
        
        index = selection[0]
        actions = self.sequence_manager.get_actions()
        action = actions[index]
        
        # Create and show assistive edit dialog
        dialog = EditActionDialog(self.app, action)
        if dialog.result:
            # Update the assistive action with edited values
            actions[index] = dialog.result
            self.sequence_manager.set_actions(actions)
            self._update_actions_display()
            self.actions_listbox.selection_set(index)
            self.status_var.set("Assistive action updated")
    
    def _start_sequence(self) -> None:
        """Start executing the assistive action sequence"""
        if not self.sequence_manager.has_actions():
            messagebox.showwarning("Accessibility Warning", "No assistive actions to execute")
            return
        
        # Get accessibility settings
        accessibility_settings = {
            "loop_sequence": self.loop_sequence.get(),
            "loop_count": self.loop_count.get(),
            "click_variation_enabled": self.click_variation_enabled.get(),
            "click_variation_pixels": self.click_variation_pixels.get(),
            "click_variation_base": self.click_variation_base.get()
        }
        
        # Start assistive sequence execution
        self.action_executor.start_sequence(
            self.sequence_manager.get_actions(),
            accessibility_settings["loop_sequence"],
            accessibility_settings["loop_count"]
        )
        
        # Minimize the window when assistive sequence starts
        self.app.iconify()
        
        # Initialize assistive sequence timing and logging
        self.log_manager.log_sequence_start()
        self.log_manager.clear_log()
        
        self.status_var.set("Assistive sequence started")
    
    def _stop_sequence(self) -> None:
        """Stop the currently running assistive sequence"""
        self.action_executor.stop_sequence()
        self.status_var.set("Assistive sequence stopped")
    
    def _save_sequence(self) -> None:
        """Save the current assistive action sequence and accessibility settings"""
        accessibility_settings = {
            "loop_sequence": self.loop_sequence.get(),
            "loop_count": self.loop_count.get(),
            "click_variation_enabled": self.click_variation_enabled.get(),
            "click_variation_pixels": self.click_variation_pixels.get(),
            "click_variation_base": self.click_variation_base.get()
        }
        
        if self.sequence_manager.save_sequence(accessibility_settings):
            self.status_var.set("Assistive sequence and accessibility settings saved")
    
    def _load_sequence(self) -> None:
        """Load an assistive action sequence and accessibility settings"""
        actions, accessibility_settings = self.sequence_manager.load_sequence()
        
        if actions:
            self.sequence_manager.set_actions(actions)
            self._update_actions_display()
            
            # Load accessibility settings
            if accessibility_settings:
                self.loop_sequence.set(accessibility_settings.get("loop_sequence", False))
                self.loop_count.set(accessibility_settings.get("loop_count", "1"))
                self.click_variation_enabled.set(accessibility_settings.get("click_variation_enabled", False))
                self.click_variation_pixels.set(accessibility_settings.get("click_variation_pixels", "3"))
                self.click_variation_base.set(accessibility_settings.get("click_variation_base", "target"))
            
            self.status_var.set("Assistive sequence and accessibility settings loaded")
    
    def _clear_log(self) -> None:
        """Clear the assistive execution log"""
        self.log_manager.clear_log()
        self.status_var.set("Assistive log cleared")

