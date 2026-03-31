"""Game business logic - reused from original app/game.py."""

from database import db
from config import STOCKS, STARTING_BUDGET
from typing import Dict, List, Tuple, Optional
import numpy as np

async def find_market_maker(spreads: Dict[str, Dict[str, float]]) -> Optional[str]:
    """Find MM with tightest spread (lowest ask - bid)."""
    if not spreads:
        return None
    
    spread_widths = {
        team: spreads[team]["ask"] - spreads[team]["bid"]
        for team in spreads
    }
    
    if not spread_widths:
        return None
    
    return min(spread_widths, key=spread_widths.get)

async def execute_trade(
    buyer: str, 
    seller: str, 
    stock: str, 
    price: float, 
    qty: int, 
    round_num: int
) -> Tuple[bool, str]:
    """Execute a trade atomically.
    
    Updates:
    - buyer cash: -price * qty
    - seller cash: +price * qty
    - buyer position: +qty shares @ cost
    - seller position: -qty shares @ cost
    - trade log entry
    
    Returns: (success, message)
    """
    try:
        cost = price * qty
        
        # Update cash for both teams
        buyer_team = await db.get_team(buyer)
        seller_team = await db.get_team(seller)
        
        if not buyer_team or not seller_team:
            return False, "Team not found"
        
        new_buyer_cash = buyer_team["cash"] - cost
        new_seller_cash = seller_team["cash"] + cost
        
        if new_buyer_cash < 0:
            return False, f"Insufficient cash for {buyer}"
        
        # Update positions and cash
        await db.update_team_cash(buyer, new_buyer_cash)
        await db.update_team_cash(seller, new_seller_cash)
        await db.upsert_position(buyer, stock, +qty, +cost)
        await db.upsert_position(seller, stock, -qty, -cost)
        
        # Log trade
        await db.log_trade(round_num, stock, buyer, seller, price, qty)
        
        return True, "Trade executed successfully"
    
    except Exception as e:
        return False, f"Trade execution failed: {str(e)}"

async def compute_team_sortino_ratios() -> Dict[str, float]:
    """Compute Sortino ratio for each team.
    
    Sortino = (return - risk_free) / downside_deviation
    Measures risk-adjusted return, penalizing only downside volatility.
    """
    teams = await db.get_teams()
    positions = await db.get_positions()
    true_prices = await db.get_true_prices()
    
    sortino_ratios = {}
    
    for team_name, team_data in teams.items():
        # Current portfolio value
        portfolio_value = team_data["cash"]
        
        # Add position values at current prices
        for pos in positions:
            if pos["team"] == team_name and pos["qty"] != 0:
                stock = pos["stock"]
                price = true_prices.get(stock, 0)
                portfolio_value += pos["qty"] * price
        
        # Return on initial investment
        initial_cash = STARTING_BUDGET
        total_return = portfolio_value - initial_cash
        return_pct = (total_return / initial_cash * 100) if initial_cash > 0 else 0
        
        # Downside deviation (only negative returns)
        downside_dev = 0
        loss_values = []
        
        for pos in positions:
            if pos["team"] == team_name and pos["qty"] != 0:
                stock = pos["stock"]
                price = true_prices.get(stock, 0)
                position_value = pos["qty"] * price
                cost_basis = pos["cost_basis"]
                
                # Loss from this position
                loss = cost_basis - position_value
                if loss > 0:
                    loss_values.append(loss)
        
        # Calculate downside deviation
        if loss_values:
            downside_dev = float(np.std(loss_values)) / initial_cash * 100
        else:
            downside_dev = 0.1  # Minimal if no losses
        
        # Sortino ratio
        if downside_dev > 0.01:
            sortino = return_pct / downside_dev
        else:
            sortino = return_pct * 10 if return_pct > 0 else 0
        
        sortino_ratios[team_name] = round(sortino, 2)
    
    return sortino_ratios

async def compute_leaderboard(round_num: int, true_prices: Dict[str, float]) -> List[Dict]:
    """Compute full leaderboard with P&L, rankings, etc."""
    teams = await db.get_teams()
    positions = await db.get_positions()
    sortino_ratios = await compute_team_sortino_ratios()
    
    entries = []
    
    for team_name, team_data in teams.items():
        cash = team_data["cash"]
        portfolio_value = cash
        positions_count = 0
        
        # Aggregate positions for this team
        for pos in positions:
            if pos["team"] == team_name and pos["qty"] != 0:
                stock = pos["stock"]
                price = true_prices.get(stock, 0)
                portfolio_value += pos["qty"] * price
                positions_count += 1
        
        pnl = portfolio_value - STARTING_BUDGET
        pnl_pct = (pnl / STARTING_BUDGET * 100) if STARTING_BUDGET > 0 else 0
        
        entries.append({
            "team": team_name,
            "cash": round(cash, 2),
            "portfolio_value": round(portfolio_value, 2),
            "pnl": round(pnl, 2),
            "pnl_pct": round(pnl_pct, 2),
            "sortino_ratio": sortino_ratios.get(team_name, 0),
            "positions_count": positions_count,
        })
    
    # Sort by portfolio value (descending)
    entries.sort(key=lambda x: x["portfolio_value"], reverse=True)
    
    # Add rank
    for rank, entry in enumerate(entries, 1):
        entry["rank"] = rank
    
    return entries

async def settle_round(round_num: int, true_prices: Dict[str, float]) -> Dict[str, Any]:
    """Settle a round: convert all positions to cash using true prices.
    
    Returns summary of settlement.
    """
    teams = await db.get_teams()
    settlements = {}
    
    for team_name in teams.keys():
        cash_change = await db.settle_positions(team_name, true_prices)
        
        # Update team cash
        team = await db.get_team(team_name)
        new_cash = team["cash"] + cash_change
        await db.update_team_cash(team_name, new_cash)
        
        settlements[team_name] = {
            "cash_change": round(cash_change, 2),
            "new_cash": round(new_cash, 2),
        }
    
    # Set true prices
    for stock, price in true_prices.items():
        await db.upsert_true_price(stock, price)
    
    # Delete spreads for this round
    await db.delete_spreads_for_round(round_num)
    
    return settlements
