import subprocess
import sys
import os


project_root = os.path.dirname(os.path.abspath(__file__))


requirements_path = os.path.join(project_root, "requirements.txt")

try:
    print(f" Installing packages from: {requirements_path}")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_path])
    print(" Installation completed successfully.")
except FileNotFoundError:
    print(" requirements.txt not found in the root directory.")
except subprocess.CalledProcessError as e:
    print(f" pip failed: {e}")
