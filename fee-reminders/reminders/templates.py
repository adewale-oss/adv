TEMPLATE = """To: {email}
Subject: Payment reminder for invoice {number}

Dear {customer},

Invoice {number} for NGN {amount:,.2f} was due on {due} and is now {days} days overdue.
Please pay at your earliest convenience.

Accounts team
"""
