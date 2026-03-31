"""Game state endpoints."""

from fastapi import APIRouter, HTTPException, Query
from schemas import GameStateResponse, PhaseTransition
from database import db
from game_logic import compute_leaderboard, settle_round
from websocket import manager

router = APIRouter(prefix="/api/game", tags=["game"])

@router.get("/state", response_model=GameStateResponse)
async def get_game_state():
    """Get current game state."""
    try:
        state = await db.get_game_state()
        return GameStateResponse(**state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/state/transition")
async def transition_phase(transition: PhaseTransition):
    """Admin: Transition game phase."""
    try:
        current_state = await db.get_game_state()
        
        if transition.phase == "reveal" and transition.true_prices:
            # Settle positions for all teams
            settlements = await settle_round(current_state["round"], transition.true_prices)
            
            # Compute leaderboard
            leaderboard = await compute_leaderboard(current_state["round"], transition.true_prices)
            
            # Update game state
            next_phase = "complete" if current_state["round"] >= 9 else "submit"
            next_round = current_state["round"] + 1 if transition.phase == "reveal" else current_state["round"]
            
            await db.set_game_state(
                phase=next_phase,
                round=next_round,
                game_over=(next_round > 9)
            )
            
            # Broadcast to all teams
            message = {
                "type": "game_state_changed",
                "phase": next_phase,
                "round": next_round,
                "leaderboard": leaderboard,
                "settlements": settlements,
            }
            await manager.broadcast_to_all(message)
        else:
            # Simple phase transition
            await db.set_game_state(phase=transition.phase)
            
            message = {
                "type": "game_state_changed",
                "phase": transition.phase,
            }
            await manager.broadcast_to_channel("admin", message)
        
        return await db.get_game_state()
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/state/reset")
async def reset_game():
    """Admin: Reset game to initial state."""
    try:
        # Delete all data
        await db.delete_all_teams()
        
        # Reset game state
        await db.set_game_state(
            round=1,
            phase="setup",
            market_maker=None,
            game_over=False
        )
        
        # Broadcast reset to admin
        message = {
            "type": "game_reset",
            "status": "success"
        }
        await manager.broadcast_to_channel("admin", message)
        
        return {"status": "Game reset successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stats")
async def get_game_stats():
    """Get current game statistics."""
    try:
        teams = await db.get_teams()
        positions = await db. get_positions()
        game_state = await db.get_game_state()
        
        return {
            "teams_count": len(teams),
            "positions_count": len(positions),
            "round": game_state["round"],
            "phase": game_state["phase"],
            "market_maker": game_state["market_maker"],
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
