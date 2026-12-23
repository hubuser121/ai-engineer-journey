import json
import random
import datetime

data = '{"title": "VPN down", "priority": "High"}'
ticket = json.loads(data)
print(ticket["title"])
print(ticket["priority"])

ticket2 = {"title": "Password reset", "priority": "Medium", "status": "Open"}
text = json.dumps(ticket2)
print(text)
print(type(text))

print(random.randint(1000, 9999))
print(datetime.date.today())
