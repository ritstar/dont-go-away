# Mouse Mover App

A cross-platform Python application that simulates mouse activity to keep your system awake and prevent status changes (e.g., in Teams, Slack). Built with **PyQt6** for a modern, dark-mode GUI.

## Features
- **Prevent Sleep**: Keeps your computer awake using OS-specific commands (`caffeinate` on macOS, `SetThreadExecutionState` on Windows).
- **Status Helper**: Simulates mouse movement to keep your "Active" status in chat applications.
- **Random Movement**: Option to move mouse randomly or just jitter in place (pixel-shift) to be less intrusive.
- **Modern UI**: Clean, dark-themed interface.
- **Timer**: Set a duration for how long the app should run.

## Requirements
- Python 3.9+
- PyQt6
- pyautogui
- pillow

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd dont-go-away
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the application:

```bash
python main.py
```

1.  Enter the duration in minutes.
2.  Toggle "Random Movement" or "Keep System Awake" as desired.
3.  Click **Start**.

## License
MIT
