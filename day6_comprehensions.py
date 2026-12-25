tickets = [
    {"title": "VPN", "status": "Open"},
    {"title": "Password", "status": "Closed"},
]

# List comprehension: for each ticket, if status is Open, take title
open_titles = [t["title"] for t in tickets if t["status"] == "Open"]
print(open_titles)  # ['VPN']

# Lambda: small one-line function
double = lambda x: x * 2
print(double(5))  # 10
