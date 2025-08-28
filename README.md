# Accessibility Assistant - Assistive Technology Tool

A Python application designed to help people with disabilities automate computer interactions. This assistive technology tool provides automation features to enhance accessibility and independence for users with motor, visual, or cognitive disabilities.

## Features

### Assistive Action Types
- **Assistive Clicks**: Left, right, and middle mouse clicks with accessibility variations
- **Assistive Keyboard Input**: Single key presses for accessibility assistance
- **Assistive Key Combinations**: Two-key combinations (e.g., CTRL + 1) for accessibility shortcuts
- **Assistive Delays**: Configurable delays between actions for accessibility timing

### Accessibility Features
- **Real-time Assistive Cursor Tracking**: Shows current mouse coordinates for accessibility assistance
- **Assistive Action Sequences**: Chain multiple accessibility actions together
- **Assistive Loop Support**: Repeat entire accessibility sequences multiple times
- **Assistive Randomization**: Add natural timing variations between accessibility actions
- **Assistive Click Variations**: Add slight position variations for more natural accessibility interactions
- **Assistive Human-like Movement**: Advanced mouse movement algorithms that mimic natural accessibility patterns

### Accessibility Interface
- **Large, Accessible Interface**: Designed for users with visual impairments
- **Assistive Action Editing**: Double-click or use "Edit Selected" to modify accessibility actions
- **Assistive Save/Load**: Save and load accessibility sequences for reuse
- **Assistive Execution Log**: Real-time logging with millisecond timestamps for accessibility debugging
- **Assistive Status Updates**: Clear feedback on accessibility operation status

## Installation

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Accessibility Assistant**:
   ```bash
   python main.py
   ```

## Usage

### Creating Assistive Actions

1. **Assistive Click Actions**:
   - Select "click" as the assistive action type
   - Choose click type (left, right, middle)
   - Enter X and Y coordinates or use "Get Current Assistive Position"
   - Optionally enable accessibility click variations

2. **Assistive Keyboard Actions**:
   - Select "keyboard" as the assistive action type
   - Enter the key to press (e.g., "space", "enter", "tab")

3. **Assistive Key Combinations**:
   - Select "key_combo" as the assistive action type
   - Enter two keys (e.g., "ctrl", "1")

4. **Assistive Delay Actions**:
   - Select "delay" as the assistive action type
   - Enter duration in seconds

### Accessibility Settings

- **Loop Entire Assistive Sequence**: Repeat the entire accessibility sequence
- **Number of Assistive Loops**: Set number of repetitions (0 = infinite accessibility assistance)
- **Enable Assistive Click Variation**: Add slight position variations for accessibility
- **Max Pixel Variation**: Maximum pixel offset for accessibility click variations
- **Variation Base**: Choose between "target" (assistive click position) or "current" (cursor position)

### Managing Assistive Actions

- **Add Assistive Action**: Create new accessibility actions
- **Edit Selected Assistive Action**: Modify existing accessibility actions
- **Remove Selected Assistive Action**: Delete accessibility actions
- **Clear All Assistive Actions**: Remove all accessibility actions
- **Move Assistive Actions**: Reorder accessibility actions in the sequence

### Accessibility Execution

- **Start Assistive Sequence**: Begin executing the accessibility sequence
- **Stop Assistive Sequence**: Halt the current accessibility execution
- **Save Assistive Sequence**: Save accessibility actions and settings to file
- **Load Assistive Sequence**: Load previously saved accessibility sequences

## Accessibility Safety Features

- **Failsafe Mechanism**: Move mouse to top-left corner to stop accessibility execution
- **Assistive Error Handling**: Comprehensive error messages for accessibility issues
- **Assistive Validation**: Input validation for all accessibility parameters
- **Assistive Threading**: Non-blocking accessibility execution for responsive interface

## Example Accessibility Use Cases

### Motor Disability Assistance
- Automate repetitive clicking tasks
- Create accessibility shortcuts for common actions
- Reduce physical strain with automated sequences

### Visual Impairment Support
- Use assistive cursor tracking to locate positions
- Create accessibility sequences for screen reader navigation
- Automate accessibility testing procedures

### Cognitive Disability Assistance
- Simplify complex multi-step accessibility procedures
- Create consistent accessibility workflows
- Reduce cognitive load with automated accessibility tasks

## File Format

Accessibility sequences are saved in JSON format:

```json
{
  "actions": [
    {
      "type": "click",
      "click_type": "left",
      "x": 100,
      "y": 200,
      "variation_enabled": false,
      "variation_pixels": 3,
      "variation_base": "target",
      "randomize": false
    },
    {
      "type": "keyboard",
      "key": "space",
      "randomize": true,
      "min_delay": 0.5,
      "max_delay": 2.0
    }
  ],
  "accessibility_settings": {
    "loop_sequence": false,
    "loop_count": "1",
    "click_variation_enabled": false,
    "click_variation_pixels": "3",
    "click_variation_base": "target"
  }
}
```

## Troubleshooting

### Common Accessibility Issues

1. **"ModuleNotFoundError: No module named 'keyboard'"**
   - Solution: Run `pip install -r requirements.txt`

2. **Assistive actions not executing**
   - Check that the accessibility assistant has proper permissions
   - Ensure no other applications are blocking accessibility input

3. **Assistive mouse movement issues**
   - Verify that the accessibility assistant is not being blocked by security software
   - Check that the target coordinates are within screen bounds

4. **Assistive sequence not looping**
   - Verify that "Loop entire assistive sequence" is enabled
   - Check that the loop count is set to a value greater than 0

## Requirements

- Python 3.7+
- pyautogui==0.9.54
- keyboard==0.13.5
- tkinter (usually included with Python)

## Accessibility Compliance

This assistive technology tool is designed with accessibility in mind:
- Large, high-contrast interface elements
- Clear, descriptive labels and messages
- Keyboard-accessible controls
- Screen reader compatible text
- Configurable timing for users with different accessibility needs

## Support

For accessibility support or questions about assistive technology features, please refer to the application's built-in help system or consult with accessibility professionals.
