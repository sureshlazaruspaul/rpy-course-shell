# type: ignore
# file: notification_app.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌, processing: ⚙️

from plyer import notification

student_name: str = "Suresh Paul"
title: str = "Print a number"
message: int = 1234

notification.notify(
    title=f"Submission by {student_name}: {title}",
    message=str(message)
)

