import os
import subprocess
import sys

def setup():
    print("Setting up the Multi-Agent AI System...")
    
    # Install requirements
    print("Installing requirements...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Download spaCy model
    print("Downloading spaCy models...")
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    
    print("\nSetup complete! You can now run the system using 'python runner.py'.")

if __name__ == "__main__":
    setup()
