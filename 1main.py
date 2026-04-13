#!/usr/bin/env python3
"""
Daily Routine Tracker - Python Developer Workflow
Based on the Draw.io Flowchart
"""

import tkinter as tk
from gui import RoutineTrackerGUI
from Routine import DailyRoutine

def main():
    """Main application entry point"""
    print("🌅 Starting Daily Routine Tracker...")
    
    # Initialize routine tracker
    routine = DailyRoutine()
    
    # Create GUI
    root = tk.Tk()
    app = RoutineTrackerGUI(root, routine)
    root.mainloop()

if __name__ == "__main__":
    main()