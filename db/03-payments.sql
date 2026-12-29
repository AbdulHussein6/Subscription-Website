CREATE TABLE payments (
  id serial PRIMARY KEY,
  paid_on date NOT NULL,
  shop text NOT NULL,
  amount numeric(10,2) NOT NULL
);

INSERT INTO payments (paid_on, shop, amount)
VALUES
  ('2026-09-15', 'Netflix', 149),
  ('2026-10-15', 'Netflix', 149),
  ('2026-11-15', 'Netflix', 149),
  ('2026-12-15', 'Netflix', 149),
  ('2026-10-03', 'Old Gym', 399),
  ('2026-11-03', 'Old Gym', 399),
  ('2026-12-03', 'Old Gym', 399),
  ('2025-11-20', 'Photo Storage', 990),
  ('2026-11-20', 'Photo Storage', 990),
  ('2026-12-01', 'Food Store', 412),
  ('2026-12-08', 'Food Store', 87),
  ('2026-12-15', 'Food Store', 655),
  ('2026-12-10', 'Shoe Shop', 1200);

GRANT SELECT, INSERT, UPDATE, DELETE ON payments TO app;
GRANT USAGE ON SEQUENCE payments_id_seq TO app;
