import os
import subprocess
import sys

# 1. Uninstall everything OpenCV-related
packages = ["opencv-python", "opencv-contrib-python", "opencv-python-headless"]
for pkg in packages:
    subprocess.check_call([sys.executable, "-m", "pip", "uninstall", "-y", pkg])

# 2. Install ONLY the GUI version
subprocess.check_call([sys.executable, "-m", "pip", "install", "opencv-python"])

print("\n--- CLEANUP COMPLETE ---")
print("Try running your main.py now.")