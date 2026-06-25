"""Notification examples showing polymorphism."""


class Notification:
    """Base notification class."""

    def __init__(self, recipient: str) -> None:
        self.recipient = recipient

    def send(self, message: str) -> str:
        """Send a notification message."""
        raise NotImplementedError("Subclasses must implement send().")


class EmailNotification(Notification):
    """Email notification implementation."""

    def send(self, message: str) -> str:
        return f"Email sent to {self.recipient}: {message}"


class SMSNotification(Notification):
    """SMS notification implementation."""

    def send(self, message: str) -> str:
        return f"SMS sent to {self.recipient}: {message}"


class TeamsNotification(Notification):
    """Microsoft Teams notification implementation."""

    def send(self, message: str) -> str:
        return f"Teams message sent to {self.recipient}: {message}"
