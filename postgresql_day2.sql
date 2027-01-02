-- PostgreSQL Day 2: users table, UNIQUE, FOREIGN KEY, CHECK, JOIN, LEFT JOIN, COUNT GROUP BY, DELETE
-- Run on DB Fiddle PostgreSQL v19

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL DEFAULT 'agent'
);

CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'Medium'
        CHECK (priority IN ('Low', 'Medium', 'High')),
    is_open BOOLEAN NOT NULL DEFAULT TRUE,
    assigned_to INTEGER REFERENCES users(id),
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

INSERT INTO users (name, email)
VALUES ('King', 'king@example.com'),
       ('Priya', 'priya@example.com')
RETURNING id, name;

INSERT INTO tickets (title, priority, assigned_to)
VALUES ('VPN not connecting', 'High', 1),
       ('Laptop slow after update', 'Medium', 2),
       ('Printer not working', 'Low', NULL)
RETURNING id, title, assigned_to;

SELECT t.id, t.title, t.priority, u.name AS agent
FROM tickets t
JOIN users u ON u.id = t.assigned_to
ORDER BY t.id;

SELECT t.id, t.title, t.priority, u.name AS agent
FROM tickets t
LEFT JOIN users u ON u.id = t.assigned_to
ORDER BY t.id;

SELECT u.name AS agent, COUNT(t.id) AS open_tickets
FROM tickets t
LEFT JOIN users u ON u.id = t.assigned_to
WHERE t.is_open = TRUE
GROUP BY u.name
ORDER BY open_tickets DESC;

DELETE FROM tickets
WHERE id = 3
RETURNING id, title;
