from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tickets = [
    {"id": 1, "title": "VPN", "status": "Open"},
    {"id": 2, "title": "Password", "status": "Closed"},
    {"id": 3, "title": "Laptop", "status": "Open"},
]


class Ticket(BaseModel):
    title: str
    priority: str


class TicketUpdate(BaseModel):
    title: str
    status: str


@app.get("/tickets")
def get_tickets(status: str = "Open"):
    return [t for t in tickets if t["status"] == status]


@app.get("/tickets/{id}")
def get_one(id: int):
    for t in tickets:
        if t["id"] == id:
            return t
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.post("/tickets")
def create_ticket(ticket: Ticket):
    return ticket


@app.put("/tickets/{id}")
def update_ticket(id: int, ticket: TicketUpdate):
    for t in tickets:
        if t["id"] == id:
            t["title"] = ticket.title
            t["status"] = ticket.status
            return t
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.delete("/tickets/{id}")
def delete_ticket(id: int):
    for t in tickets:
        if t["id"] == id:
            tickets.remove(t)
            return {"message": "Ticket deleted"}
    raise HTTPException(status_code=404, detail="Ticket not found")
