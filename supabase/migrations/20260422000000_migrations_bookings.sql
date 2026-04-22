-- =====================================================
-- Migration untuk tabel BOOKINGS (Abrar)
-- Dijalankan di Supabase SQL Editor atau via CLI
-- =====================================================

CREATE TABLE IF NOT EXISTS bookings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    
    -- Customer info
    customer_id UUID NOT NULL,
    customer_name VARCHAR(255) NOT NULL,
    customer_email VARCHAR(255) NOT NULL,
    
    -- Pet info
    pet_id UUID NOT NULL,
    pet_name VARCHAR(255) NOT NULL,
    pet_type VARCHAR(50) NOT NULL,
    
    -- Room info
    room_id UUID NOT NULL,
    room_name VARCHAR(255) NOT NULL,
    
    -- Dates & pricing
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    total_days INTEGER NOT NULL,
    price_per_day NUMERIC(12, 2) NOT NULL,
    additional_services JSONB DEFAULT '[]'::jsonb,
    total_price NUMERIC(12, 2) NOT NULL,
    
    -- Notes & status
    special_notes TEXT DEFAULT '',
    status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (status IN ('pending', 'approved', 'rejected', 'checked_in', 'checked_out', 'cancelled')),
    rejection_reason TEXT DEFAULT '',
    approved_by UUID,
    approved_at TIMESTAMPTZ,
    payment_status VARCHAR(20) NOT NULL DEFAULT 'unpaid'
        CHECK (payment_status IN ('unpaid', 'paid', 'refunded')),
    
    -- Timestamps
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Indexes untuk performa query
CREATE INDEX IF NOT EXISTS idx_bookings_status ON bookings(status);
CREATE INDEX IF NOT EXISTS idx_bookings_customer_id ON bookings(customer_id);
CREATE INDEX IF NOT EXISTS idx_bookings_created_at ON bookings(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_bookings_check_in ON bookings(check_in_date);

-- Trigger untuk auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trigger_bookings_updated_at ON bookings;
CREATE TRIGGER trigger_bookings_updated_at
    BEFORE UPDATE ON bookings
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Comment untuk dokumentasi
COMMENT ON TABLE bookings IS 'Tabel booking penitipan hewan - dikelola oleh Abrar';
COMMENT ON COLUMN bookings.status IS 'pending|approved|rejected|checked_in|checked_out|cancelled';
COMMENT ON COLUMN bookings.payment_status IS 'unpaid|paid|refunded';
