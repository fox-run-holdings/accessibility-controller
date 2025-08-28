"""
Assistive Action Executor - Handles execution of accessibility actions and sequences
Provides assistive technology execution for people with disabilities.
"""

import time
import random
import threading
import pyautogui
from typing import Dict, Any, Optional
from datetime import datetime

from mouse_controller import MouseController
from log_manager import LogManager


class ActionExecutor:
    def __init__(self, mouse_controller: MouseController, log_manager: LogManager):
        self.mouse_controller = mouse_controller
        self.log_manager = log_manager
        self.sequence_start_time: Optional[float] = None
        self.is_running = False
    
    def start_sequence(self, actions: list, loop_sequence: bool, loop_count: str) -> None:
        """Start executing the assistive action sequence"""
        if not actions:
            return
        
        if self.is_running:
            return
        
        self.is_running = True
        self.sequence_start_time = time.time()
        
        # Start execution in a separate thread for accessibility
        thread = threading.Thread(
            target=self._execute_sequence_thread, 
            args=(actions, loop_sequence, loop_count),
            daemon=True
        )
        thread.start()
    
    def stop_sequence(self) -> None:
        """Stop the currently running assistive sequence"""
        self.is_running = False
        if self.sequence_start_time:
            total_time = (time.time() - self.sequence_start_time) * 1000
            self.log_manager.log(f"[{total_time:.0f}ms] Assistive sequence stopped")
    
    def _execute_sequence_thread(self, actions: list, loop_sequence: bool, loop_count: str) -> None:
        """Execute the assistive action sequence in a separate thread"""
        try:
            if loop_sequence:
                self._execute_sequence_with_loops(actions, loop_count)
            else:
                self._execute_sequence_normal(actions)
        except Exception as e:
            self.log_manager.log(f"Accessibility Error: {e}")
        finally:
            self.is_running = False
    
    def _execute_sequence_normal(self, actions: list) -> None:
        """Execute the assistive action sequence normally without looping"""
        for i, action in enumerate(actions):
            if not self.is_running:
                break
            
            # Execute the assistive action
            self._execute_action(action)
            
            # Wait before next assistive action if not the last one
            if i < len(actions) - 1 and self.is_running:
                self._wait_between_actions(action)
    
    def _execute_sequence_with_loops(self, actions: list, loop_count: str) -> None:
        """Execute the assistive action sequence with sequence-level looping support"""
        try:
            loop_count_int = int(loop_count)
            if loop_count_int < 0:
                return
        except ValueError:
            return
        
        # Determine max loops (0 = infinite) for accessibility assistance
        max_loops = float('inf') if loop_count_int == 0 else loop_count_int
        
        current_loop = 0
        while self.is_running and (max_loops == float('inf') or current_loop < max_loops):
            current_loop += 1
            
            # Execute all assistive actions in the sequence
            for i, action in enumerate(actions):
                if not self.is_running:
                    break
                
                # Execute the assistive action
                self._execute_action(action)
                
                # Wait before next assistive action if not the last one
                if i < len(actions) - 1 and self.is_running:
                    self._wait_between_actions(action, current_loop)
            
            # Wait between loops if not the last loop for accessibility
            if self.is_running and (max_loops == float('inf') or current_loop < max_loops):
                time.sleep(1.0)  # 1 second between assistive loops
    
    def _execute_action(self, action: Dict[str, Any]) -> None:
        """Execute a single assistive action"""
        try:
            action_type = action["type"]
            
            # Log assistive action start with timestamp
            if self.sequence_start_time:
                elapsed_ms = (time.time() - self.sequence_start_time) * 1000
                self.log_manager.log(f"[{elapsed_ms:.0f}ms] Executing assistive action: {action_type}")
            
            if action_type == "click":
                self._execute_click_action(action)
            elif action_type == "keyboard":
                self._execute_keyboard_action(action)
            elif action_type == "key_combo":
                self._execute_key_combo_action(action)
            elif action_type == "delay":
                self._execute_delay_action(action)
                
        except Exception as e:
            raise Exception(f"Failed to execute assistive {action_type} action: {e}")
    
    def _execute_click_action(self, action: Dict[str, Any]) -> None:
        """Execute an assistive click action"""
        click_type = action["click_type"]
        x, y = action["x"], action["y"]
        variation_enabled = action.get("variation_enabled", False)
        variation_pixels = action.get("variation_pixels", 3)
        variation_base = action.get("variation_base", "target")
        
        # Use the mouse controller for assistive clicking
        final_x, final_y = self.mouse_controller.click_with_variation(
            x, y, click_type, variation_enabled, variation_pixels, variation_base
        )
        
        if variation_enabled:
            self.log_manager.log(f"Performed assistive {click_type} click at ({final_x}, {final_y}) with accessibility variation")
        else:
            self.log_manager.log(f"Performed assistive {click_type} click at ({final_x}, {final_y})")
    
    def _execute_keyboard_action(self, action: Dict[str, Any]) -> None:
        """Execute an assistive keyboard action"""
        key = action["key"]
        pyautogui.press(key)
        self.log_manager.log(f"Pressed assistive key: {key}")
    
    def _execute_key_combo_action(self, action: Dict[str, Any]) -> None:
        """Execute an assistive key combo action"""
        key1, key2 = action["key1"], action["key2"]
        pyautogui.hotkey(key1, key2)
        self.log_manager.log(f"Pressed assistive combo: {key1} + {key2}")
    
    def _execute_delay_action(self, action: Dict[str, Any]) -> None:
        """Execute an assistive delay action"""
        if action.get("randomize"):
            # Use randomized delay between min and max for accessibility
            duration = random.uniform(action["min_delay"], action["max_delay"])
            self.log_manager.log(f"Assistive delay for {duration:.2f} seconds (randomized)...")
        else:
            # Use static delay duration for accessibility
            duration = action["duration"]
            self.log_manager.log(f"Assistive delay for {duration} seconds...")
        
        time.sleep(duration)
        self.log_manager.log(f"Assistive delay completed ({duration:.2f}s)")
    
    def _wait_between_actions(self, action: Dict[str, Any], current_loop: int = None) -> None:
        """Wait between assistive actions with optional logging"""
        if action.get("randomize"):
            delay = random.uniform(action["min_delay"], action["max_delay"])
            if current_loop:
                self.log_manager.log(f"Assistive loop {current_loop}: Waiting {delay:.2f}s before next action...")
            else:
                self.log_manager.log(f"Waiting {delay:.2f}s before next assistive action...")
            time.sleep(delay)
        else:
            # Log the default delay for accessibility
            if self.sequence_start_time:
                elapsed_ms = (time.time() - self.sequence_start_time) * 1000
                if current_loop:
                    self.log_manager.log(f"[{elapsed_ms:.0f}ms] Assistive loop {current_loop}: Waiting 0.5s before next action...")
                else:
                    self.log_manager.log(f"[{elapsed_ms:.0f}ms] Waiting 0.5s before next assistive action...")
            time.sleep(0.5)  # Default delay for accessibility
