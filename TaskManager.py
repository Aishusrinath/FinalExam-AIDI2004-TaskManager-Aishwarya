# Final Exam AIDI 2004 - Aishwarya

class TaskManager:
    def addTask(self, title, priority):
        return {"title": title, "priority": priority}

    def deleteTask(self, task_id):
        """Delete a task by its ID."""
        return f"Task {task_id} deleted"