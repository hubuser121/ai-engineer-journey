# FastAPI Day 3: uvicorn, /docs, async def, status codes
# Run server (real computer): uvicorn main:app --reload
# main = file main.py, app = app = FastAPI() variable
# Test page auto-created by FastAPI: http://127.0.0.1:8000/docs
# Programiz has no fastapi module, so async and status codes are simulated.

import asyncio


async def get_ticket_async(name):
    print("Start", name)
    await asyncio.sleep(1)  # pretend database wait
    print("Done", name)


async def main():
    await asyncio.gather(
        get_ticket_async("VPN"),
        get_ticket_async("Laptop"),
    )


def create_ticket(title):
    if title == "":
        return 422, "Title missing"
    return 201, "Ticket created: " + title


def get_ticket(ticket_id):
    tickets = {1: "VPN", 2: "Laptop"}
    if ticket_id not in tickets:
        return 404, "Ticket not found"
    return 200, tickets[ticket_id]


if __name__ == "__main__":
    asyncio.run(main())
    print(create_ticket("VPN"))
    print(create_ticket(""))
    print(get_ticket(1))
    print(get_ticket(99))
