-- Supplementary demo, not a listing from the book.
-- Use a disposable database and psql -v ON_ERROR_STOP=1 -f rls_demo.sql.
-- Run as a database administrator able to create roles and set role.
-- The trusted application must set user identity after authentication; a
-- database client able to set this variable directly can impersonate users.
-- This is NOT a complete production authentication design.
BEGIN;
CREATE ROLE handbook_rls_demo_user NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE SCHEMA handbook_rls_demo;
CREATE TABLE handbook_rls_demo.records (owner_id text NOT NULL, payload text NOT NULL);
INSERT INTO handbook_rls_demo.records VALUES ('alice', 'A'), ('bob', 'B');
ALTER TABLE handbook_rls_demo.records ENABLE ROW LEVEL SECURITY;
ALTER TABLE handbook_rls_demo.records FORCE ROW LEVEL SECURITY;
CREATE POLICY own_records ON handbook_rls_demo.records FOR SELECT TO handbook_rls_demo_user
    USING (owner_id = nullif(current_setting('handbook.user_id', true), ''));
GRANT USAGE ON SCHEMA handbook_rls_demo TO handbook_rls_demo_user;
GRANT SELECT ON handbook_rls_demo.records TO handbook_rls_demo_user;
SET LOCAL ROLE handbook_rls_demo_user;
DO $$ BEGIN
    IF (SELECT count(*) FROM handbook_rls_demo.records) <> 0 THEN
        RAISE EXCEPTION 'Missing identity should see no rows';
    END IF;
END $$;
SELECT set_config('handbook.user_id', 'alice', true);
DO $$ BEGIN
    IF (SELECT count(*) FROM handbook_rls_demo.records) <> 1
       OR EXISTS (SELECT 1 FROM handbook_rls_demo.records WHERE owner_id <> 'alice') THEN
        RAISE EXCEPTION 'Cross-user isolation failed';
    END IF;
END $$;
RESET ROLE;
ROLLBACK;
