"""Trading endpoints."""

from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect, Query
from schemas import TradeExecute, TradeResponse, LeaderboardResponse, LeaderboardEntry
from database import db
from game_logic import execute_trade, find_market_maker, compute_leaderboard
from websocket import manager
import asyncio
from typing import List

router = APIRouter(prefix="/api/trades", tags=["trades"])

@router.post("/execute", response_model=TradeResponse)
async def execute_trade_endpoint(trade: TradeExecute):
    """Execute a trade (user endpoint)."""
    try:
        # Get current game state
        game_state = await db.get_game_state()
        
        if game_state["phase"] != "trade":
            raise HTTPException(status_code=400, detail="Trading not active in this phase")
        
        if game_state["round"] != trade.round:
            raise HTTPException(status_code=400, detail="Invalid round number")
        
        # Get market maker
        spreads = await db.get_spreads(trade.round)
        market_maker = await find_market_maker(spreads)
        
        if not market_maker:
            raise HTTPException(status_code=400, detail="No market maker set")
        
        # Determine buyer and seller based on side
        if trade.side == "buy":
            # User buys from MM at MM's ask price
            buyer = "user_team"  # Would be current authenticated team
            seller = market_maker
            adjusted_price = spreads[market_maker]["ask"]
        else:
            # User sells to MM at MM's bid price
            buyer = market_maker
            seller = "user_team"
            adjusted_price = spreads[market_maker]["bid"]
        
        # Execute trade
        success, message = await execute_trade(
            buyer, seller, trade.stock, 
            adjusted_price, trade.qty, trade.round
        )
        
        if not success:
            raise HTTPException(status_code=400, detail=message)
        
        # Get trade details
        trades = await db.get_trade_log(trade.round)
        last_trade = trades[-1] if trades else None
        
        response = TradeResponse(**last_trade)
        
        # Broadcast trade notification
        message_data = {
            "type": "trade_executed",
            "trade": last_trade,
        }
        await manager.broadcast_to_all(message_data)
        
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/log", response_model=List[TradeResponse])
async def get_trade_log(round_num: int = Query(..., ge=1, le=9)):
    """Get all trades for a round."""
    try:
        trades = await db.get_trade_log(round_num)
        return [TradeResponse(**t) for t in trades]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/leaderboard", response_model=LeaderboardResponse)
async def get_leaderboard(round_num: int = Query(..., ge=1, le=9)):
    """Get current leaderboard."""
    try:
        from datetime import datetime
        from config import settings
        
        game_state = await db.get_game_state()
        true_prices = await db.get_true_prices()
        
        # Use provided prices or current true prices
        prices = true_prices or {stock: 100.0 for stock in settings.STOCKS}
        
        entries = await compute_leaderboard(round_num, prices)
        
        return LeaderboardResponse(
            round=round_num,
            phase=game_state["phase"],
            timestamp=datetime.utcnow(),
            entries=[LeaderboardEntry(**e) for e in entries]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.websocket("/leaderboard/live")
async def websocket_leaderboard(websocket: WebSocket, team: str):
    """WebSocket: Live leaderboard updates."""
    await manager.connect(websocket, team)
    
    try:
        while True:
            # Receive messages (for keep-alive or explicit updates)
            data = await websocket.receive_text()
            
            if data == "ping":
                await websocket.send_json({"type": "pong"})
    
    except WebSocketDisconnect:
        await manager.disconnect(websocket, team)
    except Exception as e:
        await manager.disconnect(websocket, team)
