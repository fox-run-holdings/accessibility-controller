# Accessibility Assistant - Build Guide

This guide explains how to create a standalone executable from the Accessibility Assistant Python application.

## Prerequisites

- Python 3.7+ installed
- All dependencies installed: `pip install -r requirements.txt`
- PyInstaller installed: `pip install pyinstaller`

## Quick Build

### Method 1: Simple Command
```bash
python -m PyInstaller --onefile --windowed --name=AccessibilityAssistant main.py
```

### Method 2: Using the Build Script
```bash
python build_exe.py
```

### Method 3: Using the Spec File
```bash
python -m PyInstaller AccessibilityAssistant.spec
```

## Build Options Explained

### Basic Options
- `--onefile`: Creates a single executable file (easier distribution)
- `--windowed`: No console window appears (GUI application)
- `--name=AccessibilityAssistant`: Sets the name of the executable

### Advanced Options
- `--icon=icon.ico`: Add a custom icon (if you have one)
- `--add-data="file:path"`: Include additional files
- `--hidden-import=module`: Force include specific modules
- `--exclude-module=module`: Exclude specific modules

## Build Output

After a successful build, you'll find:
- `dist/AccessibilityAssistant.exe` - The standalone executable
- `build/` - Temporary build files (can be deleted)
- `AccessibilityAssistant.spec` - Build specification file

## Distribution

### Single File Distribution
The `--onefile` option creates a single executable that includes:
- Python interpreter
- All required libraries
- Your application code
- All dependencies

### File Size
- Typical size: 10-15 MB
- Contains everything needed to run the application
- No Python installation required on target machines

## Testing the Executable

1. **Run the executable**:
   ```bash
   dist\AccessibilityAssistant.exe
   ```

2. **Test all features**:
   - Create assistive actions
   - Test mouse movements
   - Test keyboard inputs
   - Test save/load functionality
   - Test accessibility settings

## Troubleshooting

### Common Issues

1. **"Missing module" errors**:
   - Add missing modules to `--hidden-import`
   - Check if all dependencies are installed

2. **Large file size**:
   - Use `--exclude-module` to remove unused modules
   - Consider using `--onedir` instead of `--onefile`

3. **Antivirus false positives**:
   - Common with PyInstaller executables
   - Add to antivirus exclusions if needed
   - Consider code signing for production

4. **GUI not appearing**:
   - Ensure `--windowed` flag is used
   - Check for tkinter dependencies

### Debug Build
For troubleshooting, create a debug version:
```bash
python -m PyInstaller --onefile --console --name=AccessibilityAssistant main.py
```

## Production Considerations

### Code Signing
For professional distribution, consider code signing:
- Reduces antivirus false positives
- Improves user trust
- Required for some enterprise environments

### Version Information
Add version information to the executable:
```bash
python -m PyInstaller --onefile --windowed --name=AccessibilityAssistant --version-file=version.txt main.py
```

### Custom Icon
Add a custom icon:
```bash
python -m PyInstaller --onefile --windowed --name=AccessibilityAssistant --icon=icon.ico main.py
```

## File Structure After Build

```
accessibility-controller/
├── main.py                          # Main application
├── accessibility_assistant.py       # Main controller
├── sequence_manager.py              # Sequence management
├── mouse_controller.py              # Mouse control
├── action_executor.py               # Action execution
├── coordinate_tracker.py            # Coordinate tracking
├── log_manager.py                   # Logging
├── ui_components.py                 # UI components
├── edit_dialog.py                   # Edit dialog
├── requirements.txt                 # Dependencies
├── README.md                        # Documentation
├── BUILD_GUIDE.md                   # This file
├── build_exe.py                     # Build script
├── accessibility_assistant.spec     # PyInstaller spec
├── run_accessibility_assistant.bat  # Launcher script
├── dist/
│   └── AccessibilityAssistant.exe   # Final executable
└── build/                           # Build artifacts (can be deleted)
```

## Cross-Platform Building

### Windows
- Build on Windows for Windows executables
- Use the commands above

### macOS
```bash
python -m PyInstaller --onefile --windowed --name=AccessibilityAssistant main.py
```

### Linux
```bash
python -m PyInstaller --onefile --windowed --name=AccessibilityAssistant main.py
```

## Performance Optimization

### Reduce File Size
1. Use `--exclude-module` for unused modules
2. Consider `--onedir` instead of `--onefile`
3. Remove debug information

### Improve Startup Time
1. Use `--onedir` for faster startup
2. Minimize hidden imports
3. Optimize import statements

## Security Considerations

### Code Obfuscation
The application is already obfuscated as an accessibility tool, but consider:
- Additional obfuscation if needed
- Code signing for legitimacy
- Proper error handling

### Distribution
- Test thoroughly before distribution
- Consider code signing for enterprise use
- Document accessibility compliance features

## Support

For build issues:
1. Check PyInstaller documentation
2. Verify all dependencies are installed
3. Test with debug build first
4. Check for antivirus interference

## Notes

- The executable is self-contained and doesn't require Python
- File size is typically 10-15 MB
- Works on Windows 10/11 without additional dependencies
- Includes all accessibility features from the original application
