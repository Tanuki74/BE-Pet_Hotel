-- ==========================================
-- SKEMA DATABASE PET HOTEL (SUPABASE / POSTGRES)
-- ==========================================

-- 1. Tabel Users
CREATE TABLE IF NOT EXISTS users (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT DEFAULT 'customer' CHECK (role IN ('admin', 'customer')),
    email_verified_at TIMESTAMP WITH TIME ZONE,
    image TEXT,
    remember_token VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. Trigger untuk handle updated_at otomasi (Opsional di Postgres)
-- CREATE OR REPLACE FUNCTION update_updated_at_column()
-- RETURNS TRIGGER AS $$
-- BEGIN
--     NEW.updated_at = NOW();
--     RETURN NEW;
-- END;
-- $$ language 'plpgsql';

-- CREATE TRIGGER update_users_updated_at
--     BEFORE UPDATE ON users
--     FOR EACH ROW
--     EXECUTE PROCEDURE update_updated_at_column();

-- 3. Row Level Security (RLS)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Public users read" ON users FOR SELECT USING (true);
CREATE POLICY "Backend insert" ON users FOR INSERT WITH CHECK (true);
CREATE POLICY "Users update own data" ON users FOR UPDATE USING (true);
CREATE POLICY "Users delete own data" ON users FOR DELETE USING (true);
