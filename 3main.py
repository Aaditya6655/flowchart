"""
GUI Implementation using Tkinter
Visual representation of the flowchart
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class RoutineTrackerGUI:
    def __init__(self, root, routine):
        self.root = root
        self.routine = routine
        self.root.title("🐍 Daily Routine Tracker - Python Developer")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        self.setup_ui()
        self.update_display()
    
    def setup_ui(self):
        """Create GUI layout"""
        # Header
        header_frame = tk.Frame(self.root, bg='#667eea', height=80)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="🌅 Daily Routine Tracker", 
                font=('Arial', 20, 'bold'), bg='#667eea', fg='white').pack(pady=20)
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left panel - Controls & Progress
        left_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        left_frame.pack(side='left', fill='y', padx=(0, 10))
        
        tk.Label(left_frame, text="📊 Progress", font=('Arial', 16, 'bold'), 
                bg='white').pack(pady=10)
        
        self.progress_var = tk.StringVar(value="0%")
        self.progress_label = tk.Label(left_frame, textvariable=self.progress_var,
                                     font=('Arial', 24, 'bold'), bg='white')
        self.progress_label.pack(pady=10)
        
        self.stats_frame = tk.Frame(left_frame, bg='white')
        self.stats_frame.pack(pady=20)
        
        # Control buttons
        btn_frame = tk.Frame(left_frame, bg='white')
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="▶️ Next Activity", command=self.next_activity,
                 bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'),
                 width=15, height=2).pack(pady=5)
        
        tk.Button(btn_frame, text="🎬 Simulate Day", command=self.simulate_day,
                 bg='#2196F3', fg='white', font=('Arial', 12, 'bold'),
                 width=15, height=2).pack(pady=5)
        
        tk.Button(btn_frame, text="📈 Show Chart", command=self.show_chart,
                 bg='#FF9800', fg='white', font=('Arial', 12, 'bold'),
                 width=15, height=2).pack(pady=5)
        
        tk.Button(btn_frame, text="🔄 Reset", command=self.reset_routine,
                 bg='#f44336', fg='white', font=('Arial', 12, 'bold'),
                 width=15, height=2).pack(pady=5)
        
        # Right panel - Timeline (Flowchart)
        right_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_frame.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_frame, text="📋 Daily Timeline (Flowchart)", 
                font=('Arial', 16, 'bold'), bg='white').pack(pady=10)
        
        # Timeline listbox
        self.timeline_listbox = tk.Listbox(right_frame, height=25, font=('Consolas', 10))
        scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.timeline_listbox.yview)
        self.timeline_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.timeline_listbox.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
    
    def update_display(self):
        """Update GUI with current routine status"""
        stats = self.routine.get_progress()
        
        # Update progress
        self.progress_var.set(f"{stats['progress_percent']:.0f}%")
        self.progress_label.configure(
            fg='#4CAF50' if stats['progress_percent'] > 50 else '#FF9800'
        )
        
        # Update stats
        for widget in self.stats_frame.winfo_children():
            widget.destroy()
        
        stat_labels = [
            f"✅ Completed: {stats['completed']}/{stats['total_activities']}",
            f"⏳ Pending: {stats['pending']}",
            f"⏰ Est. Time Left: {self.calculate_time_left():.0f} mins"
        ]
        
        for stat in stat_labels:
            tk.Label(self.stats_frame, text=stat, bg='white', 
                    font=('Arial', 11)).pack(anchor='w')
        
        # Update timeline
        self.timeline_listbox.delete(0, tk.END)
        timeline = self.routine.get_timeline()
        for item in timeline:
            status_icon = "✅" if "Completed" in item['status'] else "⏳"
            line = f"{status_icon} {item['emoji']} {item['name']} ({item['duration']}m)"
            self.timeline_listbox.insert(tk.END, line)
    
    def next_activity(self):
        """Execute next pending activity"""
        current = self.routine.get_current_activity()
        if current:
            result = self.routine.start_activity(
                self.routine.activities.index(current)
            )
            messagebox.showinfo("Activity Update", result['message'])
        else:
            messagebox.showinfo("Complete!", "🎉 Daily routine completed!")
        
        self.update_display()
    
    def simulate_day(self):
        """Simulate full day"""
        self.routine.simulate_full_day()
        self.update_display()
        messagebox.showinfo("Simulation", "🎬 Full day simulation completed!")
    
    def show_chart(self):
        """Show progress chart"""
        stats = self.routine.get_progress()
        
        fig, ax = plt.subplots(figsize=(8, 5))
        categories = ['Completed', 'Pending']
        values = [stats['completed'], stats['pending']]
        colors = ['#4CAF50', '#FF9800']
        
        ax.pie(values, labels=categories, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.set_title('Daily Routine Progress')
        
        chart_window = tk.Toplevel(self.root)
        chart_window.title("📈 Progress Chart")
        
        canvas = FigureCanvasTkAgg(fig, master=chart_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def reset_routine(self):
        """Reset routine to start"""
        self.routine.__init__()
        self.update_display()
        messagebox.showinfo("Reset", "🔄 Routine reset to start!")
    
    def calculate_time_left(self):
        """Calculate estimated time remaining"""
        pending = [a.duration_minutes for a in self.routine.activities 
                  if a.status == ActivityStatus.PENDING]
        return sum(pending)