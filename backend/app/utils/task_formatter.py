class TaskFormatter:

    @staticmethod
    def format(title: str, intent: str, tasks: list):

        if not tasks:
            return {
                "success": True,
                "intent": intent,
                "message": f"🎉 No tasks found.",
                "count": 0,
                "tasks": []
            }

        priority_icons = {
            "High": "🔴",
            "Medium": "🟡",
            "Low": "🟢"
        }

        summary = f"{title}\n\n"

        task_list = []

        for task in tasks:

            icon = priority_icons.get(task.priority, "⚪")

            time = (
                task.due_time.strftime("%I:%M %p")
                if task.due_time
                else "No Time"
            )

            summary += f"{icon} {task.title} ({time})\n"

            task_list.append({
                "id": task.id,
                "title": task.title,
                "priority": task.priority,
                "due_time": str(task.due_time) if task.due_time else None,
                "status": task.status
            })

        summary += f"\nTotal Tasks: {len(tasks)}"

        return {
            "success": True,
            "intent": intent,
            "message": summary,
            "count": len(tasks),
            "tasks": task_list
        }