"""Spread submission endpoints."""

from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from schemas import SpreadSubmit, SpreadResponse
from database import db
from game_logic import find_market_maker
from websocket import manager
from typing import Dict
import asyncio

router = APIRouter(prefix="/api/spreads", tags=["spreads"])

@router.post("/submit", response_model=SpreadResponse)
async def submit_spread(spread: SpreadSubmit, team: str):
    """Submit bid/ask spread for current round (team endpoint)."""
    try:
        # Validate
        spread.validate_spread()
        
        # Get game state
        game_state = await db.get_game_state()
        
        if game_state["phase"] != "submit":
            raise HTTPException(status_code=400, detail="Spread submission not active")
        
        if game_state["round"] != spread.round:
            raise HTTPException(status_code=400, detail="Invalid round number")
        
        # Upsert spread
        success = await db.upsert_spread(spread.round, team, spread.bid, spread.ask)
        if not success:
            raise HTTPException(status_code=500, detail="Failed to submit spread")
        
        # Get all spreads for this round
        spreads = await db.get_spreads(spread.round)
        
        # Find market maker
        market_maker = await find_market_maker(spreads)
        
        # Update game state with MM (optional: only update if not set)
        if not game_state["market_maker"]:
            await db.set_game_state(market_maker=market_maker)
        
        # Broadcast spreads update to all teams
        spreads_dict = {
            team: {"bid": spreads[team]["bid"], "ask": spreads[team]["ask"]}
            for team in spreads
        }
        
        message = {
            "type": "spreads_updated",
            "spreads": spreads_dict,
            "market_maker": market_maker,
        }
        await manager.broadcast_to_all(message)
        
        return SpreadResponse(
            round=spread.round,
            team=team,
            bid=spread.bid,
            ask=spread.ask
        )
    
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("", response_model=Dict[str, Dict[str, float]])
async def get_spreads(round_num: int):
    """Get all spreads for a round."""
    try:
        spreads = await db.get_spreads(round_num)
        return {team: {"bid": s["bid"], "ask": s["ask"]} for team, s in spreads.items()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.websocket("/live")
async def websocket_spreads(websocket: WebSocket):
    """WebSocket: Live spreads updates."""
    await manager.connect(websocket)
    
    try:
        while True:
            data = await websocket.receive_text()
            
            if data == "ping":
                await websocket.send_json({"type": "pong"})
            elif data.startswith("subscribe:"):
                # Subscribe to round updates
                round_num = int(data.split(":")[1])
                # Could implement round-specific subscriptions here
    
    except WebSocketDisconnect:
        await manager.disconnect(websocket)
    except Exception as e:
        await manager.disconnect(websocket)
