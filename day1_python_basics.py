# Day 1 - Python basics refresh
# Dictionary + strings

ticket = {"user": "king", "issue": "Urgent password reset", "status": "open"}
print(ticket["user"])
print(ticket["issue"].lower())
print("urgent" in ticket["issue"].lower())


# Function: ticket priority

def ticket_priority(text):
    text = text.lower()
    if "urgent" in text:
        return "High"
    elif "password" in text:
        return "Medium"
    else:
        return "Low"


print(ticket_priority("Urgent server down"))
print(ticket_priority("Password reset needed"))
print(ticket_priority("Need new mouse"))


# List of tickets + loop

tickets = ["Urgent VPN down", "Password expired", "Laptop slow"]
for t in tickets:
    print(t, "->", ticket_priority(t))
