import random
import datetime

class AntigravityAI:
    @staticmethod
    def suggest_priority(text: str) -> str:
        text = text.lower()
        if any(word in text for word in ['urgent', 'asap', 'immediate', 'today']):
            return 'Urgent'
        if any(word in text for word in ['important', 'soon', 'critical']):
            return 'High'
        if any(word in text for word in ['later', 'maybe', 'wish']):
            return 'Low'
        return 'Medium'
        
    @staticmethod
    def auto_categorize(title: str, desc: str) -> str:
        combined = (title + " " + desc).lower()
        if any(w in combined for w in ['doctor', 'gym', 'workout', 'health', 'medicine', 'diet']):
            return 'Health'
        if any(w in combined for w in ['study', 'exam', 'homework', 'course', 'school', 'learn']):
            return 'Education'
        if any(w in combined for w in ['pay', 'bill', 'bank', 'money', 'budget', 'tax']):
            return 'Finance'
        if any(w in combined for w in ['meeting', 'project', 'client', 'code', 'office', 'boss']):
            return 'Work'
        if any(w in combined for w in ['groceries', 'home', 'clean', 'family']):
            return 'Personal'
        return 'Other'

    @staticmethod
    def generate_task_description(title: str) -> str:
        prompts = [
            f"Please ensure all steps related to '{title}' are completed efficiently.",
            f"Detailed breakdown needed for: {title}. Focus on the key objectives.",
            f"Task: {title}. Requires focus. Consider breaking into sub-tasks if needed."
        ]
        return random.choice(prompts)
        
    @staticmethod
    def break_into_subtasks(title: str) -> list:
        return [
            f"Define scope for {title}",
            "Gather necessary resources",
            "Execute initial phase",
            "Review and finalize"
        ]

    @staticmethod
    def estimate_time(title: str, priority: str) -> str:
        if priority == "Urgent":
            return "2 hours"
        elif priority == "High":
            return "4 hours"
        else:
            return "1 day"

    @staticmethod
    def get_daily_summary(tasks: list) -> str:
        pending_count = len([t for t in tasks if t['status'] != 'Completed' and t['is_deleted'] == 0])
        completed_today = len([t for t in tasks if t['status'] == 'Completed' and t['completion_date'] and t['completion_date'].startswith(datetime.datetime.now().strftime("%Y-%m-%d"))])
        
        return f"🌟 **AI Productivity Summary**: You have {pending_count} pending tasks. You've completed {completed_today} tasks today. Keep up the momentum! Remember to tackle High/Urgent tasks first."

    @staticmethod
    def motivation_tip() -> str:
        tips = [
            "The journey of a thousand miles begins with one step.",
            "Focus on the next action, not the entire mountain.",
            "You are more productive when you take small breaks.",
            "Action precedes motivation. Start doing, and motivation will follow."
        ]
        return random.choice(tips)

ai_assistant = AntigravityAI()
