\set app_password `cat /run/secrets/app_password`
CREATE ROLE app LOGIN PASSWORD :'app_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON subscriptions TO app;
GRANT USAGE ON SEQUENCE subscriptions_id_seq TO app;
