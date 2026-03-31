"""Pydantic models for request/response validation."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum

# ── Game Enums ─────────────────────────────────────────────────────────────────

class GamePhase(str, Enum):
    SETUP = "setup"
    SUBMIT = "submit"        # Teams submit spreads
    TRADE = "trade"          # Teams trade against MM
    REVEAL = "reveal"        # Admin reveals true prices
    COMPLETE = "complete"    # Round complete

# ── Game State Models ─────────────────────────────────────────────────────────

class GameStateResponse(BaseModel):
    """Current game state."""
    id: int
    round: int
    phase: GamePhase
    market_maker: Optional[str] = None
    game_over: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ── Team Models ────────────────────────────────────────────────────────────────

class TeamCreate(BaseModel):
    """Create a new team."""
    name: str = Field(..., min_length=1, max_length=100)

class TeamUpdate(BaseModel):
    """Update team cash (admin only)."""
    cash: float

class TeamResponse(BaseModel):
    """Team data response."""
    name: str
    cash: float
    created_at: Optional[datetime] = None

class Team(BaseModel):
    """Internal team model."""
    name: str
    cash: float

# ── Position Models ────────────────────────────────────────────────────────────

class PositionCreate(BaseModel):
    """Create/update a position."""
    team: str
    stock: str
    qty: int
    cost_basis: float

class PositionResponse(BaseModel):
    """Position data response."""
    id: Optional[int] = None
    team: str
    stock: str
    qty: int
    cost_basis: float
    created_at: Optional[datetime] = None

class Position(BaseModel):
    """Internal position model."""
    id: Optional[int]
    team: str
    stock: str
    qty: int
    cost_basis: float

# ── Spread Models ──────────────────────────────────────────────────────────────

class SpreadSubmit(BaseModel):
    """Market maker spread submission."""
    round: int
    bid: float = Field(..., gt=0)
    ask: float = Field(..., gt=0)
    
    def validate_spread(self):
        """Ensure bid < ask."""
        if self.bid >= self.ask:
            raise ValueError("Bid must be less than ask")

class SpreadResponse(BaseModel):
    """Spread data response."""
    round: int
    team: str
    bid: float
    ask: float
    created_at: Optional[datetime] = None

class Spread(BaseModel):
    """Internal spread model."""
    round: int
    team: str
    bid: float
    ask: float

# ── Trade Models ───────────────────────────────────────────────────────────────

class TradeExecute(BaseModel):
    """Execute a trade."""
    round: int
    stock: str
    price: float = Field(..., gt=0)
    qty: int = Field(..., gt=0)
    side: str = Field(..., pattern="^(buy|sell)$")  # buy = against MM's ask, sell = against MM's bid

class TradeResponse(BaseModel):
    """Trade data response."""
    id: Optional[int] = None
    round: int
    stock: str
    buyer: str
    seller: str
    price: float
    qty: int
    executed_at: datetime

class TradeLog(BaseModel):
    """Internal trade log."""
    round: int
    stock: str
    buyer: str
    seller: str
    price: float
    qty: int
    executed_at: datetime

# ── Session Models ─────────────────────────────────────────────────────────────

class SessionCreate(BaseModel):
    """Create browser session."""
    team: str

class SessionResponse(BaseModel):
    """Session data response."""
    session_id: str
    team: str
    claimed_at: Optional[datetime] = None

class TeamSession(BaseModel):
    """Internal team-session mapping."""
    team: str
    session_id: str

# ── Leaderboard Models ─────────────────────────────────────────────────────────

class LeaderboardEntry(BaseModel):
    """Single leaderboard entry."""
    rank: int
    team: str
    cash: float
    portfolio_value: float
    pnl: float
    pnl_pct: float
    sortino_ratio: Optional[float] = None
    positions_count: int

class LeaderboardResponse(BaseModel):
    """Full leaderboard response."""
    round: int
    phase: GamePhase
    timestamp: datetime
    entries: list[LeaderboardEntry]

class TeamsStatsResponse(BaseModel):
    """Real-time stats for all teams."""
    teams_data: Dict[str, Dict[str, Any]]  # team_name -> {cash, portfolio_value, pnl, ...}

# ── Admin Models ───────────────────────────────────────────────────────────────

class PhaseTransition(BaseModel):
    """Transition game to next phase."""
    phase: GamePhase
    true_prices: Optional[Dict[str, float]] = None  # For reveal phase

class GameReset(BaseModel):
    """Reset game to initial state."""
    confirm: bool = Field(default=False)

# ── Error Models ───────────────────────────────────────────────────────────────

class ErrorDetail(BaseModel):
    """Error response."""
    error: str
    detail: Optional[str] = None
    code: Optional[str] = None

# ── WebSocket Models ───────────────────────────────────────────────────────────

class WSMessage(BaseModel):
    """WebSocket message wrapper."""
    type: str
    data: Any
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class WSLeaderboardUpdate(BaseModel):
    """Real-time leaderboard update."""
    type: str = "leaderboard_update"
    leaderboard: LeaderboardResponse

class WSTradeUpdate(BaseModel):
    """Real-time trade notification."""
    type: str = "trade_executed"
    trade: TradeResponse
    buyer_pnl: Optional[float] = None
    seller_pnl: Optional[float] = None

class WSSpreadUpdate(BaseModel):
    """Real-time spread update."""
    type: str = "spreads_updated"
    spreads: Dict[str, Dict[str, float]]  # {team: {bid, ask}}

class WSGameStateUpdate(BaseModel):
    """Game state change notification."""
    type: str = "game_state_changed"
    game_state: GameStateResponse
