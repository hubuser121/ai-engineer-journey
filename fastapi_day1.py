from fastapi import FastAPI
app=FastAPI()
@app.get("/tickets")
def get_tickets(): return [{"title":"VPN","status":"Open"}]
@app.post("/tickets")
def create(ticket:dict): return ticket
