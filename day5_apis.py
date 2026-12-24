import json

# Simulated API GET response (JSON text from server)
response_text = '{"id": 1, "title": "VPN down", "status": "Open"}'
data = json.loads(response_text)
print(data["id"], data["title"], data["status"])

# Real API code (needs: pip install requests)
# import requests
# r = requests.get("https://jsonplaceholder.typicode.com/todos/1")
# print(r.status_code)  # 200 = success
# print(r.json())

# Simulated POST payload (dict -> JSON text to send)
payload = {"title": "Password reset", "priority": "Medium"}
print(json.dumps(payload))
