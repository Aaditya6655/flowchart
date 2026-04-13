"""
DailyRoutine class - Implements the flowchart logic
Follows exact sequence from Draw.io diagram
"""

import datetime
import time
import random
from enum import Enum
from dataclasses import dataclass
from typing import List, Dict, Optional

class ActivityStatus(Enum):
    PENDING = "⏳ Pending"
    IN_PROGRESS = "🔄 In Progress"
    COMPLETED = "✅ Completed"
    SKIPPED = "⏭️ Skipped"

@dataclass
class Activity:
    name: str
    duration_minutes: int
    category: str
    emoji: str
    status: ActivityStatus = ActivityStatus.PENDING

class DailyRoutine:
    def __init__(self):
        self.activities: List[Activity] = []
        self.current_time = datetime.datetime.now()
        self.setup_routine()
    
    def setup_routine(self):
        """Setup activities following flowchart sequence"""
        self.activities = [
            # Morning Routine (Flowchart Steps)
            Activity("🌅 Wake Up", 5, "Personal", "🌅"),
            Activity("🛁 Morning Routine", 30, "Personal", "🛁"),
            Activity("🍳 Breakfast", 20, "Personal", "🍳"),
            
            # Development Setup
            Activity("💻 Setup Dev Environment", 15, "Development", "💻"),
            Activity("🐍 VS Code + Extensions", 15, "Development", "🐍"),
            Activity("🔄 Git Pull Latest", 5, "Development", "🔄"),
            
            # Decision Point - Urgent Bugs?
            Activity("🚨 Check Urgent Bugs?", 5, "Decision", "🚨"),
            
            # Parallel Activities (Bug Fix OR Features)
            Activity("🐛 Fix Priority Bugs", 90, "Development", "🐛"),
            Activity("✨ New Features", 180, "Development", "✨"),
            
            # Testing
            Activity("🧪 Testing & QA (pytest)", 60, "Quality", "🧪"),
            
            # Afternoon
            Activity("🍱 Lunch Break", 45, "Personal", "🍱"),
            Activity("📚 Learning/Review", 60, "Learning", "📚"),
            Activity("📤 Git Push & PR", 30, "Development", "📤"),
        ]
    
    def start_activity(self, index: int) -> Dict:
        """Start an activity - simulates real time"""
        if 0 <= index < len(self.activities):
            activity = self.activities[index]
            activity.status = ActivityStatus.IN_PROGRESS
            
            # Simulate activity duration
            time.sleep(1)  # Real-time simulation
            
            # Random completion chance for demo
            if random.random() > 0.1:  # 90% success
                self.complete_activity(index)
                return {
                    "success": True,
                    "message": f"{activity.emoji} {activity.name} completed!",
                    "duration": activity.duration_minutes
                }
            else:
                activity.status = ActivityStatus.SKIPPED
                return {
                    "success": False,
                    "message": f"{activity.emoji} {activity.name} - Interrupted",
                    "duration": 0
                }
        return {"success": False, "message": "Invalid activity index"}
    
    def complete_activity(self, index: int):
        """Mark activity as completed"""
        if 0 <= index < len(self.activities):
            self.activities[index].status = ActivityStatus.COMPLETED
    
    def get_progress(self) -> Dict:
        """Get routine progress statistics"""
        total = len(self.activities)
        completed = sum(1 for a in self.activities if a.status == ActivityStatus.COMPLETED)
        progress = (completed / total) * 100
        
        return {
            "total_activities": total,
            "completed": completed,
            "pending": sum(1 for a in self.activities if a.status == ActivityStatus.PENDING),
            "progress_percent": progress,
            "current_activity": self.get_current_activity()
        }
    
    def get_current_activity(self) -> Optional[Activity]:
        """Find next pending activity"""
        for activity in self.activities:
            if activity.status == ActivityStatus.PENDING:
                return activity
        return None
    
    def get_timeline(self) -> List[Dict]:
        """Get visual timeline for GUI"""
        return [
            {
                "name": a.name,
                "emoji": a.emoji,
                "status": a.status.value,
                "duration": a.duration_minutes,
                "category": a.category
            }
            for a in self.activities
        ]

    def simulate_full_day(self):
        """Simulate complete day following flowchart"""
        print("🎬 Simulating full developer day...")
        for i, activity in enumerate(self.activities):
            print(f"⏰ {activity.emoji} {activity.name}...")
            result = self.start_activity(i)
            print(f"   → {result['message']}")
            time.sleep(0.5)  # Pace simulation