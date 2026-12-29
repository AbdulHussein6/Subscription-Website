CREATE TABLE subscriptions (
  id serial PRIMARY KEY,
  name text NOT NULL,
  price numeric(10,2) NOT NULL,
  currency text NOT NULL,
  how_often text NOT NULL,
  last_paid date NOT NULL
);

INSERT INTO subscriptions (name, price, currency, how_often, last_paid)
VALUES
  ('Netflix', 149, 'SEK', 'monthly', '2026-12-15'),
  ('Spotify', 129, 'SEK', 'monthly', '2026-12-20');
