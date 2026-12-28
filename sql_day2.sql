CREATE TABLE tickets(id INTEGER PRIMARY KEY,title TEXT,user_id INTEGER);
CREATE TABLE users(id INTEGER PRIMARY KEY,name TEXT);
INSERT INTO tickets VALUES(1,'VPN',1),(2,'Password',2);
INSERT INTO users VALUES(1,'King'),(2,'Sam');
SELECT tickets.title,users.name FROM tickets JOIN users ON tickets.user_id=users.id;
SELECT status,COUNT(*) FROM orders GROUP BY status;
DELETE FROM tickets WHERE id=2;
SELECT * FROM tickets ORDER BY id DESC LIMIT 1;
