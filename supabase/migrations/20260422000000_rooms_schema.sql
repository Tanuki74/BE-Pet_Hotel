-- ==========================================
-- SKEMA TABEL ROOMS
-- ==========================================

CREATE TABLE IF NOT EXISTS rooms (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    room_number TEXT UNIQUE NOT NULL,
    type TEXT NOT NULL,
    price NUMERIC NOT NULL DEFAULT 0,
    status TEXT DEFAULT 'available' CHECK (status IN ('available', 'occupied', 'maintenance')),
    description TEXT,
    image TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Row Level Security (RLS)
ALTER TABLE rooms ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Public rooms read" ON rooms FOR SELECT USING (true);
CREATE POLICY "Admin full access" ON rooms FOR ALL USING (true);
