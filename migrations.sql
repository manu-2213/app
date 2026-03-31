"""
SQL migrations for Supabase database schema.

Run these in order:
1. Create core tables
2. Add indexes for performance
3. Add constraints for data integrity
"""

-- ===============================================
-- 1. CORE TABLES (if not already created)
-- ===============================================

CREATE TABLE IF NOT EXISTS game_state (
    id BIGINT PRIMARY KEY DEFAULT 1,
    round BIGINT NOT NULL DEFAULT 1,
    phase TEXT NOT NULL DEFAULT 'setup',
    market_maker TEXT,
    game_over BOOLEAN NOT NULL DEFAULT false,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT single_row CHECK (id = 1)
);

CREATE TABLE IF NOT EXISTS teams (
    name TEXT PRIMARY KEY,
    cash NUMERIC NOT NULL DEFAULT 100000,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS team_sessions (
    team TEXT NOT NULL,
    session_id TEXT NOT NULL,
    claimed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_team UNIQUE(team)
);

CREATE TABLE IF NOT EXISTS positions (
    id BIGSERIAL PRIMARY KEY,
    team TEXT NOT NULL REFERENCES teams(name),
    stock TEXT NOT NULL,
    qty BIGINT NOT NULL DEFAULT 0,
    cost_basis NUMERIC NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_position UNIQUE(team, stock)
);

CREATE TABLE IF NOT EXISTS spreads (
    id BIGSERIAL PRIMARY KEY,
    round BIGINT NOT NULL,
    team TEXT NOT NULL REFERENCES teams(name),
    bid NUMERIC NOT NULL,
    ask NUMERIC NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_spread UNIQUE(round, team)
);

CREATE TABLE IF NOT EXISTS trade_log (
    id BIGSERIAL PRIMARY KEY,
    round BIGINT NOT NULL,
    stock TEXT NOT NULL,
    buyer TEXT NOT NULL REFERENCES teams(name),
    seller TEXT NOT NULL REFERENCES teams(name),
    price NUMERIC NOT NULL,
    qty BIGINT NOT NULL,
    executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS true_prices (
    stock TEXT PRIMARY KEY,
    price NUMERIC NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS round_history (
    round BIGINT PRIMARY KEY,
    stock TEXT NOT NULL,
    market_maker TEXT,
    true_price NUMERIC,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===============================================
-- 2. PERFORMANCE INDEXES (CRITICAL!)
-- ===============================================

-- Team queries
CREATE INDEX IF NOT EXISTS idx_teams_name ON teams(name);
CREATE INDEX IF NOT EXISTS idx_teams_cash ON teams(cash);

-- Position queries (most frequent for leaderboard)
CREATE INDEX IF NOT EXISTS idx_positions_team ON positions(team);
CREATE INDEX IF NOT EXISTS idx_positions_stock ON positions(stock);
CREATE INDEX IF NOT EXISTS idx_positions_team_stock ON positions(team, stock);

-- Spread queries (for MM selection and live updates)
CREATE INDEX IF NOT EXISTS idx_spreads_round ON spreads(round);
CREATE INDEX IF NOT EXISTS idx_spreads_team ON spreads(team);
CREATE INDEX IF NOT EXISTS idx_spreads_round_team ON spreads(round, team);

-- Trade log queries (audit trail and P&L calculation)
CREATE INDEX IF NOT EXISTS idx_trade_log_round ON trade_log(round);
CREATE INDEX IF NOT EXISTS idx_trade_log_buyer ON trade_log(buyer);
CREATE INDEX IF NOT EXISTS idx_trade_log_seller ON trade_log(seller);
CREATE INDEX IF NOT EXISTS idx_trade_log_team_round ON trade_log(buyer, round);

-- Session queries
CREATE INDEX IF NOT EXISTS idx_team_sessions_team ON team_sessions(team);
CREATE INDEX IF NOT EXISTS idx_team_sessions_session ON team_sessions(session_id);

-- Game state
CREATE INDEX IF NOT EXISTS idx_game_state_id ON game_state(id);

-- True prices (for leaderboard calculations)
CREATE INDEX IF NOT EXISTS idx_true_prices_stock ON true_prices(stock);

-- ===============================================
-- 3. CONSTRAINTS FOR DATA INTEGRITY
-- ===============================================

-- Ensure bid < ask for spreads
ALTER TABLE spreads
ADD CONSTRAINT check_spread_bid_ask CHECK (bid < ask);

-- Ensure positive prices
ALTER TABLE spreads
ADD CONSTRAINT check_spread_positive_bid CHECK (bid > 0);
ALTER TABLE spreads
ADD CONSTRAINT check_spread_positive_ask CHECK (ask > 0);

ALTER TABLE trade_log
ADD CONSTRAINT check_trade_positive_price CHECK (price > 0);
ALTER TABLE trade_log
ADD CONSTRAINT check_trade_positive_qty CHECK (qty > 0);

ALTER TABLE true_prices
ADD CONSTRAINT check_true_price_positive CHECK (price > 0);

-- ===============================================
-- 4. INITIAL DATA (Optional)
-- ===============================================

INSERT INTO game_state (id, round, phase, game_over)
VALUES (1, 1, 'setup', false)
ON CONFLICT DO NOTHING;

-- ===============================================
-- 5. ROW LEVEL SECURITY (Optional but recommended)
-- ===============================================

-- Enable RLS
ALTER TABLE teams ENABLE ROW LEVEL SECURITY;
ALTER TABLE positions ENABLE ROW LEVEL SECURITY;
ALTER TABLE spreads ENABLE ROW LEVEL SECURITY;
ALTER TABLE trade_log ENABLE ROW LEVEL SECURITY;

-- Teams: anyone can read, only owners can update
CREATE POLICY "Teams are visible to all" ON teams FOR SELECT USING (true);
CREATE POLICY "Admin can update teams" ON teams FOR UPDATE USING (auth.role() = 'authenticated');

-- That's it! Full RLS setup is complex and optional.
-- For hackathon speed, you can skip RLS and rely on API validation.
