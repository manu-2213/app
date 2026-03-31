"""Supabase database client with optimized queries."""

from supabase import create_client, Client as SupabaseClient
from typing import Optional, Dict, List, Any
import asyncio
from config import settings

class Database:
    """Supabase database wrapper with optimized queries."""
    
    def __init__(self):
        self.client: SupabaseClient = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_KEY
        )
    
    # ── Game State ─────────────────────────────────────────────────────────────
    
    async def get_game_state(self) -> Dict[str, Any]:
        """Get current game state (singleton)."""
        try:
            response = self.client.table("game_state").select("*").eq("id", 1).single().execute()
            return response.data
        except Exception as e:
            raise Exception(f"Failed to get game state: {str(e)}")
    
    async def set_game_state(self, **kwargs) -> Dict[str, Any]:
        """Update game state."""
        try:
            response = self.client.table("game_state").update(kwargs).eq("id", 1).execute()
            return response.data[0] if response.data else {}
        except Exception as e:
            raise Exception(f"Failed to update game state: {str(e)}")
    
    # ── Teams ──────────────────────────────────────────────────────────────────
    
    async def get_teams(self) -> Dict[str, Dict[str, Any]]:
        """Get all teams (with indexed query)."""
        try:
            response = self.client.table("teams").select("name,cash,created_at").order("name").execute()
            return {row["name"]: row for row in response.data}
        except Exception as e:
            raise Exception(f"Failed to get teams: {str(e)}")
    
    async def get_team(self, team_name: str) -> Optional[Dict[str, Any]]:
        """Get single team by name."""
        try:
            response = self.client.table("teams").select("*").eq("name", team_name).single().execute()
            return response.data
        except Exception:
            return None
    
    async def add_team(self, name: str, cash: float = 100_000) -> bool:
        """Add new team."""
        try:
            self.client.table("teams").insert({"name": name, "cash": cash}).execute()
            return True
        except Exception:
            return False
    
    async def update_team_cash(self, team: str, cash: float) -> bool:
        """Update team cash (admin)."""
        try:
            self.client.table("teams").update({"cash": cash}).eq("name", team).execute()
            return True
        except Exception:
            return False
    
    async def delete_all_teams(self) -> bool:
        """Delete all teams (careful!)."""
        try:
            self.client.table("team_sessions").delete().neq("team", "").execute()
            self.client.table("teams").delete().neq("name", "").execute()
            return True
        except Exception:
            return False
    
    # ── Sessions ───────────────────────────────────────────────────────────────
    
    async def get_sessions(self) -> Dict[str, str]:
        """Get all team->session_id mappings."""
        try:
            response = self.client.table("team_sessions").select("team,session_id").execute()
            return {row["team"]: row["session_id"] for row in response.data}
        except Exception as e:
            raise Exception(f"Failed to get sessions: {str(e)}")
    
    async def get_team_for_session(self, session_id: str) -> Optional[str]:
        """Get team for session_id."""
        try:
            response = self.client.table("team_sessions").select("team").eq("session_id", session_id).execute()
            if response.data:
                return response.data[0]["team"]
            return None
        except Exception:
            return None
    
    async def claim_team(self, team: str, session_id: str) -> bool:
        """Claim team for session (idempotent)."""
        try:
            # Check if already claimed
            existing = self.client.table("team_sessions").select("*").eq("team", team).execute()
            if existing.data:
                # Already claimed, verify it's by this session or update
                self.client.table("team_sessions").delete().eq("team", team).execute()
            
            # Insert new claim
            self.client.table("team_sessions").insert({"team": team, "session_id": session_id}).execute()
            return True
        except Exception:
            return False
    
    async def release_team(self, team: str) -> bool:
        """Release team from session."""
        try:
            self.client.table("team_sessions").delete().eq("team", team).execute()
            return True
        except Exception:
            return False
    
    # ── Positions ──────────────────────────────────────────────────────────────
    
    async def get_positions(self) -> List[Dict[str, Any]]:
        """Get all positions with indexed query."""
        try:
            response = self.client.table("positions").select("*").execute()
            return response.data
        except Exception as e:
            raise Exception(f"Failed to get positions: {str(e)}")
    
    async def get_positions_by_team(self, team: str) -> List[Dict[str, Any]]:
        """Get positions for specific team (indexed)."""
        try:
            response = self.client.table("positions").select("*").eq("team", team).execute()
            return response.data
        except Exception as e:
            raise Exception(f"Failed to get positions for {team}: {str(e)}")
    
    async def get_position(self, team: str, stock: str) -> Optional[Dict[str, Any]]:
        """Get single position."""
        try:
            response = self.client.table("positions").select("*").eq("team", team).eq("stock", stock).execute()
            return response.data[0] if response.data else None
        except Exception:
            return None
    
    async def upsert_position(self, team: str, stock: str, qty_delta: int, cost_delta: float) -> bool:
        """Upsert position with delta (qty += qty_delta, cost_basis += cost_delta)."""
        max_retries = 10
        for attempt in range(max_retries):
            try:
                # Get current position
                existing = await self.get_position(team, stock)
                
                if existing:
                    new_qty = existing["qty"] + qty_delta
                    new_cost = existing["cost_basis"] + cost_delta
                    self.client.table("positions").update({
                        "qty": new_qty,
                        "cost_basis": new_cost
                    }).eq("id", existing["id"]).execute()
                else:
                    # Insert new position
                    self.client.table("positions").insert({
                        "team": team,
                        "stock": stock,
                        "qty": qty_delta,
                        "cost_basis": cost_delta
                    }).execute()
                return True
            except Exception as e:
                if attempt == max_retries - 1:
                    raise Exception(f"Failed to upsert position after {max_retries} retries: {str(e)}")
                await asyncio.sleep(0.05 * (attempt + 1))  # Exponential backoff
        return False
    
    async def settle_positions(self, team: str, true_prices: Dict[str, float]) -> float:
        """Settle all positions for a team (convert to cash), return total cash change."""
        try:
            positions = await self.get_positions_by_team(team)
            cash_change = 0.0
            
            for pos in positions:
                if pos["qty"] != 0:
                    settlement_value = pos["qty"] * true_prices.get(pos["stock"], 0)
                    cash_change += settlement_value
                    # Delete the position
                    self.client.table("positions").delete().eq("id", pos["id"]).execute()
            
            return cash_change
        except Exception as e:
            raise Exception(f"Failed to settle positions for {team}: {str(e)}")
    
    # ── Spreads ────────────────────────────────────────────────────────────────
    
    async def get_spreads(self, round_num: int) -> Dict[str, Dict[str, float]]:
        """Get all spreads for round (indexed query)."""
        try:
            response = self.client.table("spreads").select("team,bid,ask").eq("round", round_num).execute()
            return {row["team"]: {"bid": row["bid"], "ask": row["ask"]} for row in response.data}
        except Exception as e:
            raise Exception(f"Failed to get spreads for round {round_num}: {str(e)}")
    
    async def upsert_spread(self, round_num: int, team: str, bid: float, ask: float) -> bool:
        """Upsert spread for team."""
        try:
            # Try to update first
            existing = self.client.table("spreads").select("id").eq("round", round_num).eq("team", team).execute()
            
            if existing.data:
                self.client.table("spreads").update({"bid": bid, "ask": ask}).eq("id", existing.data[0]["id"]).execute()
            else:
                self.client.table("spreads").insert({"round": round_num, "team": team, "bid": bid, "ask": ask}).execute()
            return True
        except Exception as e:
            raise Exception(f"Failed to upsert spread: {str(e)}")
    
    async def delete_spreads_for_round(self, round_num: int) -> bool:
        """Delete all spreads for round (after reveal)."""
        try:
            self.client.table("spreads").delete().eq("round", round_num).execute()
            return True
        except Exception as e:
            raise Exception(f"Failed to delete spreads: {str(e)}")
    
    # ── Trade Log ──────────────────────────────────────────────────────────────
    
    async def log_trade(self, round_num: int, stock: str, buyer: str, seller: str, price: float, qty: int) -> bool:
        """Log a trade to the trade_log table."""
        try:
            self.client.table("trade_log").insert({
                "round": round_num,
                "stock": stock,
                "buyer": buyer,
                "seller": seller,
                "price": price,
                "qty": qty
            }).execute()
            return True
        except Exception as e:
            raise Exception(f"Failed to log trade: {str(e)}")
    
    async def get_trade_log(self, round_num: int) -> List[Dict[str, Any]]:
        """Get all trades for round (indexed query)."""
        try:
            response = self.client.table("trade_log").select("*").eq("round", round_num).order("executed_at").execute()
            return response.data
        except Exception as e:
            raise Exception(f"Failed to get trade log: {str(e)}")
    
    # ── True Prices ────────────────────────────────────────────────────────────
    
    async def get_true_prices(self) -> Dict[str, float]:
        """Get all true prices."""
        try:
            response = self.client.table("true_prices").select("stock,price").execute()
            return {row["stock"]: row["price"] for row in response.data}
        except Exception as e:
            raise Exception(f"Failed to get true prices: {str(e)}")
    
    async def upsert_true_price(self, stock: str, price: float) -> bool:
        """Set true price for stock."""
        try:
            existing = self.client.table("true_prices").select("stock").eq("stock", stock).execute()
            
            if existing.data:
                self.client.table("true_prices").update({"price": price}).eq("stock", stock).execute()
            else:
                self.client.table("true_prices").insert({"stock": stock, "price": price}).execute()
            return True
        except Exception as e:
            raise Exception(f"Failed to upsert true price: {str(e)}")
    
    # ── Round History ──────────────────────────────────────────────────────────
    
    async def get_round_history(self) -> List[Dict[str, Any]]:
        """Get all round history."""
        try:
            response = self.client.table("round_history").select("*").order("round").execute()
            return response.data
        except Exception as e:
            raise Exception(f"Failed to get round history: {str(e)}")

# Global database instance
db = Database()
