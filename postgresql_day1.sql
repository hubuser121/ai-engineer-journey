-- PostgreSQL Day 1: tables, types, PRIMARY KEY, DEFAULT, INSERT RETURNING, SELECT, UPDATE
-- Run on DB Fiddle PostgreSQL v19 (Neon compute was stuck waking)

CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'Medium',
    is_open BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

INSERT INTO tickets (title)
VALUES ('VPN');

INSERT INTO tickets (title, priority)
VALUES ('laptop password reset', 'High');

SELECT id, title, priority, is_open, created_at
FROM tickets
WHERE is_open = TRUE
ORDER BY id DESC
LIMIT 10;

UPDATE tickets
SET is_open = FALSE
WHERE id = 1
RETURNING id, title, is_open;
