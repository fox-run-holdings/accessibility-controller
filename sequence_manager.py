"""
Assistive Action Manager - Handles accessibility action sequences and management
Provides tools for creating and managing assistive technology automation sequences.
"""

import json
from typing import List, Dict, Any
from tkinter import messagebox, filedialog


class SequenceManager:
    def __init__(self):
        self.actions = []
        self.is_running = False
        self.current_thread = None
        
    def add_action(self, action: Dict[str, Any]) -> bool:
        """Add a new assistive action to the sequence"""
        try:
            self.actions.append(action)
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add assistive action: {e}")
            return False
    
    def remove_action(self, index: int) -> bool:
        """Remove assistive action at specified index"""
        try:
            if 0 <= index < len(self.actions):
                del self.actions[index]
                return True
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to remove assistive action: {e}")
            return False
    
    def clear_actions(self) -> bool:
        """Clear all assistive actions from the sequence"""
        try:
            self.actions.clear()
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Failed to clear assistive actions: {e}")
            return False
    
    def move_action_up(self, index: int) -> bool:
        """Move assistive action up in the sequence"""
        try:
            if index > 0 and index < len(self.actions):
                self.actions[index], self.actions[index-1] = self.actions[index-1], self.actions[index]
                return True
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to move assistive action up: {e}")
            return False
    
    def move_action_down(self, index: int) -> bool:
        """Move assistive action down in the sequence"""
        try:
            if index >= 0 and index < len(self.actions) - 1:
                self.actions[index], self.actions[index+1] = self.actions[index+1], self.actions[index]
                return True
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to move assistive action down: {e}")
            return False
    
    def get_actions(self) -> List[Dict[str, Any]]:
        """Get all assistive actions in the sequence"""
        return self.actions.copy()
    
    def set_actions(self, actions: List[Dict[str, Any]]) -> None:
        """Set the assistive action sequence"""
        self.actions = actions.copy()
    
    def has_actions(self) -> bool:
        """Check if sequence has any assistive actions"""
        return len(self.actions) > 0
    
    def get_action_count(self) -> int:
        """Get the number of assistive actions in the sequence"""
        return len(self.actions)
    
    def save_sequence(self, global_settings: Dict[str, Any]) -> bool:
        """Save the current assistive action sequence and accessibility settings to a file"""
        if not self.actions:
            messagebox.showwarning("Warning", "No assistive actions to save")
            return False
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("Accessibility files", "*.json"), ("All files", "*.*")],
            title="Save Assistive Action Sequence"
        )
        
        if filename:
            try:
                data = {
                    "actions": self.actions,
                    "accessibility_settings": global_settings
                }
                
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
                return True
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save assistive sequence: {e}")
                return False
        return False
    
    def load_sequence(self) -> tuple[List[Dict[str, Any]], Dict[str, Any]]:
        """Load an assistive action sequence and accessibility settings from a file"""
        filename = filedialog.askopenfilename(
            filetypes=[("Accessibility files", "*.json"), ("All files", "*.*")],
            title="Load Assistive Action Sequence"
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                
                # Handle both new format (with accessibility settings) and old format (actions only)
                if isinstance(data, dict) and "actions" in data:
                    # New format with accessibility settings
                    actions = data["actions"]
                    accessibility_settings = data.get("accessibility_settings", {})
                else:
                    # Old format - just actions array
                    actions = data
                    accessibility_settings = {}
                
                return actions, accessibility_settings
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load assistive sequence: {e}")
                return [], {}
        
        return [], {}
