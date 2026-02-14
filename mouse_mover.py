import threading
import time
import random
import platform
import subprocess
import ctypes
import pyautogui

class MouseMover:
    def __init__(self):
        self.running = False
        self.paused = False
        self.thread = None
        self.keep_awake_process = None
        self.stop_event = threading.Event()

    def start_movement(self, duration_minutes, random_movement=False, keep_awake=False):
        if self.running:
            return

        self.running = True
        self.stop_event.clear()
        self.thread = threading.Thread(target=self._run, args=(duration_minutes, random_movement, keep_awake))
        self.thread.daemon = True
        self.thread.start()

    def stop_movement(self):
        self.running = False
        self.stop_event.set()
        if self.thread:
            self.thread.join(timeout=1)
        self._disable_keep_awake()

    def _run(self, duration_minutes, random_movement, keep_awake):
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        if keep_awake:
            self._enable_keep_awake()

        try:
            while self.running and time.time() < end_time:
                if self.stop_event.is_set():
                    break

                # Mouse movement logic
                current_x, current_y = pyautogui.position()
                
                if random_movement:
                    offset_x = random.randint(-5, 5)
                    offset_y = random.randint(-5, 5)
                else:
                    # Jitter in place (1 pixel move)
                    offset_x = random.choice([-1, 1])
                    offset_y = random.choice([-1, 1])

                # Move and move back to avoid actually displacing cursor too much
                # Move and move back to avoid actually displacing cursor too much
                pyautogui.moveRel(offset_x, offset_y)
                time.sleep(0.5) # Wait longer to ensure OS registers the move
                pyautogui.moveRel(-offset_x, -offset_y)

                # Wait for 60 seconds or until stopped/interrupted
                # Check every 1 second to be responsive to stop command
                for _ in range(10): # Move every 10 seconds
                    if self.stop_event.is_set() or not self.running:
                        break
                    time.sleep(1)
        finally:
            self.running = False
            self._disable_keep_awake()

    def _enable_keep_awake(self):
        system = platform.system()
        if system == "Darwin": # macOS
            try:
                # preventing system sleep (display, idle, disk)
                self.keep_awake_process = subprocess.Popen(['caffeinate', '-d', '-i', '-m', '-w', str(subprocess.os.getpid())])
            except Exception as e:
                print(f"Failed to enable keep awake on macOS: {e}")
        elif system == "Windows":
            try:
                # ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
                ES_CONTINUOUS = 0x80000000
                ES_SYSTEM_REQUIRED = 0x00000001
                ES_DISPLAY_REQUIRED = 0x00000002
                ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED)
            except Exception as e:
                print(f"Failed to enable keep awake on Windows: {e}")

    def _disable_keep_awake(self):
        if self.keep_awake_process:
            self.keep_awake_process.terminate()
            self.keep_awake_process = None
        
        if platform.system() == "Windows":
            try:
                ES_CONTINUOUS = 0x80000000
                ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
            except Exception:
                pass
