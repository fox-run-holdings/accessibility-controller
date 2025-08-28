#!/usr/bin/env python3
"""
Accessibility Assistant - Main Entry Point
A Python application designed to help people with disabilities automate computer interactions.
Provides assistive technology features for enhanced accessibility and independence.
"""

from accessibility_assistant import AccessibilityAssistant

def main():
    """Main entry point for the accessibility assistant"""
    try:
        app = AccessibilityAssistant()
        app.run()
    except KeyboardInterrupt:
        print("\nAccessibility Assistant interrupted by user")
    except Exception as e:
        print(f"Error starting Accessibility Assistant: {e}")

if __name__ == "__main__":
    main()
