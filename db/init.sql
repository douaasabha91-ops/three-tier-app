-- init.sql
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    text VARCHAR(255)
);

INSERT INTO messages (text) VALUES ('Hello from PostgreSQL!');
