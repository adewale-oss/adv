"""Write a payment reminder for every overdue, unpaid invoice."""
from reminders.jobs import send_reminders

if __name__ == "__main__":
    send_reminders()
