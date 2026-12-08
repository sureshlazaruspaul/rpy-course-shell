# type: ignore
# file: notification_app.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌, processing: ⚙️

from plyer import notification

notification.notify(
    title="message title",
    message="hi! How r u?"
)