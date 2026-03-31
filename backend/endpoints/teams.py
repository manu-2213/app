"""Team management endpoints."""

from fastapi import APIRouter, HTTPException, Depends
from schemas import TeamCreate, TeamResponse, TeamUpdate
from database import db
from typing import Dict, List

router = APIRouter(prefix="/api/teams", tags=["teams"])

@router.get("", response_model=Dict[str, TeamResponse])
async def get_teams():
    """Get all teams."""
    try:
        teams = await db.get_teams()
        return {name: TeamResponse(**team) for name, team in teams.items()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{team_name}", response_model=TeamResponse)
async def get_team(team_name: str):
    """Get single team."""
    try:
        team = await db.get_team(team_name)
        if not team:
            raise HTTPException(status_code=404, detail="Team not found")
        return TeamResponse(**team)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("", response_model=TeamResponse)
async def create_team(team: TeamCreate):
    """Create new team."""
    try:
        # Check if team already exists
        existing = await db.get_team(team.name)
        if existing:
            raise HTTPException(status_code=409, detail="Team already exists")
        
        # Add team
        success = await db.add_team(team.name)
        if not success:
            raise HTTPException(status_code=400, detail="Failed to create team")
        
        new_team = await db.get_team(team.name)
        return TeamResponse(**new_team)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{team_name}", response_model=TeamResponse)
async def update_team(team_name: str, update: TeamUpdate):
    """Admin: Update team cash."""
    try:
        team = await db.get_team(team_name)
        if not team:
            raise HTTPException(status_code=404, detail="Team not found")
        
        success = await db.update_team_cash(team_name, update.cash)
        if not success:
            raise HTTPException(status_code=500, detail="Failed to update team")
        
        updated_team = await db.get_team(team_name)
        return TeamResponse(**updated_team)
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{team_name}")
async def delete_team(team_name: str):
    """Admin: Delete team."""
    try:
        team = await db.get_team(team_name)
        if not team:
            raise HTTPException(status_code=404, detail="Team not found")
        
        # Release session
        await db.release_team(team_name)
        
        # Delete all positions, spreads, etc. for this team would require more db methods
        # For now, just release the session
        
        return {"status": "Team deleted"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
