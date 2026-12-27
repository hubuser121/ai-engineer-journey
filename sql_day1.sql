CREATE TABLE tickets(id INTEGER,title TEXT,status TEXT);
INSERT INTO tickets VALUES(1,'VPN','Open'),(2,'Password','Closed');
SELECT title FROM tickets WHERE status='Open';
UPDATE tickets SET status='Open' WHERE id=2;
SELECT * FROM tickets;
SELECT COUNT(*) FROM tickets WHERE status='Open';
