"""
Assistive Mouse Controller - Handles accessible mouse movements and interactions
Provides assistive technology features for people with motor disabilities.
"""

import time
import random
import pyautogui
from typing import Tuple


class MouseController:
    def __init__(self):
        # Configure pyautogui for assistive technology
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
    
    def move_mouse_smoothly(self, target_x: int, target_y: int, duration: float = 0.5) -> None:
        """Move mouse smoothly to target position with assistive technology features"""
        try:
            current_x, current_y = pyautogui.position()
            
            # Calculate distance for accessibility assistance
            distance = ((target_x - current_x) ** 2 + (target_y - current_y) ** 2) ** 0.5
            
            # Adjust duration based on distance with accessibility considerations
            if distance > 100:
                base_duration = duration * (distance / 100)
                # Add variation for natural assistive movement
                duration = min(base_duration * random.uniform(0.8, 1.2), 2.5)
            else:
                # Add variation for shorter assistive movements
                duration = duration * random.uniform(0.7, 1.3)
            
            # Choose easing function for accessible movement
            easing_functions = [
                pyautogui.easeOutQuad,
                pyautogui.easeOutCubic,
                pyautogui.easeOutQuart,
                pyautogui.easeOutExpo
            ]
            easing = random.choice(easing_functions)
            
            # Add slight variation for natural assistive movement
            final_x = target_x + random.randint(-2, 2)
            final_y = target_y + random.randint(-2, 2)
            
            # Use pyautogui's smooth movement with assistive technology
            pyautogui.moveTo(final_x, final_y, duration=duration, tween=easing)
            
            # Add micro-adjustments for accessibility assistance
            if distance > 50:  # Only for longer assistive movements
                time.sleep(duration * 0.3)  # Wait 30% into movement
                # Small adjustment for accessibility
                micro_x = final_x + random.randint(-1, 1)
                micro_y = final_y + random.randint(-1, 1)
                pyautogui.moveTo(micro_x, micro_y, duration=0.1)
            
        except Exception as e:
            # Fallback to instant movement if assistive movement fails
            pyautogui.moveTo(target_x, target_y)
    
    def move_mouse_human_like(self, target_x: int, target_y: int, duration: float = 0.5) -> None:
        """Advanced assistive mouse movement with natural variations for accessibility"""
        try:
            current_x, current_y = pyautogui.position()
            
            # Calculate distance for assistive technology
            distance = ((target_x - current_x) ** 2 + (target_y - current_y) ** 2) ** 0.5
            
            # Determine movement complexity based on distance for accessibility
            if distance < 20:
                # Short distance: direct assistive movement
                self.move_mouse_smoothly(target_x, target_y, duration * random.uniform(0.8, 1.2))
            elif distance < 100:
                # Medium distance: slight curve for accessibility
                self.move_mouse_with_curve(current_x, current_y, target_x, target_y, duration)
            else:
                # Long distance: complex curve with accessibility corrections
                self.move_mouse_with_complex_curve(current_x, current_y, target_x, target_y, duration)
                
        except Exception as e:
            # Fallback to simple assistive movement
            pyautogui.moveTo(target_x, target_y)
    
    def move_mouse_with_curve(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: float) -> None:
        """Move mouse with a slight curved path for assistive technology"""
        try:
            # Create a control point for the curve (slight deviation for accessibility)
            mid_x = (start_x + end_x) / 2
            mid_y = (start_y + end_y) / 2
            
            # Add random curve for natural assistive movement
            curve_x = mid_x + random.randint(-20, 20)
            curve_y = mid_y + random.randint(-20, 20)
            
            # Move through the curve in segments for accessibility
            segments = random.randint(3, 6)
            for i in range(segments + 1):
                t = i / segments
                # Quadratic Bezier curve for assistive movement
                x = (1 - t) ** 2 * start_x + 2 * (1 - t) * t * curve_x + t ** 2 * end_x
                y = (1 - t) ** 2 * start_y + 2 * (1 - t) * t * curve_y + t ** 2 * end_y
                
                segment_duration = duration / segments * random.uniform(0.8, 1.2)
                pyautogui.moveTo(int(x), int(y), duration=segment_duration)
                
        except Exception as e:
            pyautogui.moveTo(end_x, end_y, duration=duration)
    
    def move_mouse_with_complex_curve(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: float) -> None:
        """Move mouse with complex curve and potential corrections for assistive technology"""
        try:
            # First, move with a curve for accessibility
            self.move_mouse_with_curve(start_x, start_y, end_x, end_y, duration * 0.8)
            
            # Sometimes add a small correction for assistive technology
            if random.random() < 0.3:  # 30% chance
                current_x, current_y = pyautogui.position()
                correction_x = end_x + random.randint(-3, 3)
                correction_y = end_y + random.randint(-3, 3)
                pyautogui.moveTo(correction_x, correction_y, duration=0.1)
            
        except Exception as e:
            pyautogui.moveTo(end_x, end_y, duration=duration)
    
    def click_with_variation(self, x: int, y: int, click_type: str = "left", 
                           variation_enabled: bool = False, variation_pixels: int = 3, 
                           variation_base: str = "target") -> Tuple[int, int]:
        """Click with optional position variation for assistive technology"""
        try:
            if variation_enabled:
                # Determine base position for accessibility variation
                if variation_base == "current":
                    base_x, base_y = pyautogui.position()
                else:  # "target"
                    base_x, base_y = x, y
                
                # Add random variation for assistive technology
                offset_x = random.randint(-variation_pixels, variation_pixels)
                offset_y = random.randint(-variation_pixels, variation_pixels)
                final_x = base_x + offset_x
                final_y = base_y + offset_y
            else:
                final_x, final_y = x, y
            
            # Move mouse with assistive technology movement
            self.move_mouse_human_like(final_x, final_y)
            
            # Add small pause before clicking for accessibility
            time.sleep(random.uniform(0.05, 0.15))
            
            # Perform the assistive click
            if click_type == "left":
                pyautogui.click(final_x, final_y)
            elif click_type == "right":
                pyautogui.rightClick(final_x, final_y)
            elif click_type == "middle":
                pyautogui.middleClick(final_x, final_y)
            
            # Add small pause after clicking for accessibility
            time.sleep(random.uniform(0.02, 0.08))
                
            return final_x, final_y
            
        except Exception as e:
            raise Exception(f"Failed to perform assistive click: {e}")
    
    def get_current_position(self) -> Tuple[int, int]:
        """Get current mouse position for assistive technology"""
        return pyautogui.position()
