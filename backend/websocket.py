"""WebSocket connection manager and handlers for real-time updates."""

from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict, Set, List, Optional
from datetime import datetime
import json
import asyncio
from collections import defaultdict
from schemas import WSMessage, WSLeaderboardUpdate, WSTradeUpdate, LeaderboardResponse, LeaderboardEntry

class ConnectionManager:
    """Manages WebSocket connections for real-time updates."""
    
    def __init__(self):
        # active_connections: {team_name: [WebSocket, ...]}
        self.active_connections: Dict[str, List[WebSocket]] = defaultdict(list)
        # broadcasters: {channel_name: [WebSocket, ...]}
        self.broadcasters: Dict[str, Set[WebSocket]] = defaultdict(set)
        self.lock = asyncio.Lock()
    
    async def connect(self, websocket: WebSocket, team: Optional[str] = None):
        """Register a new WebSocket connection."""
        await websocket.accept()
        
        async with self.lock:
            if team:
                self.active_connections[team].append(websocket)
            else:
                # Anonymous connection (e.g., admin panel)
                self.broadcasters["admin"].add(websocket)
    
    async def disconnect(self, websocket: WebSocket, team: Optional[str] = None):
        """Unregister a WebSocket connection."""
        async with self.lock:
            if team and team in self.active_connections:
                try:
                    self.active_connections[team].remove(websocket)
                except ValueError:
                    pass
            
            for channel in self.broadcasters.values():
                channel.discard(websocket)
    
    async def broadcast_to_team(self, team: str, message: dict):
        """Send message to all connections for a team."""
        async with self.lock:
            connections = self.active_connections.get(team, [])
            dead_connections = []
            
            for connection in connections:
                try:
                    await connection.send_json(message)
                except Exception:
                    dead_connections.append(connection)
            
            # Clean up dead connections
            for conn in dead_connections:
                try:
                    self.active_connections[team].remove(conn)
                except ValueError:
                    pass
    
    async def broadcast_to_all(self, message: dict, exclude_team: Optional[str] = None):
        """Send message to all connected teams."""
        async with self.lock:
            dead_connections = defaultdict(list)
            
            for team, connections in self.active_connections.items():
                if exclude_team and team == exclude_team:
                    continue
                
                for connection in connections:
                    try:
                        await connection.send_json(message)
                    except Exception:
                        dead_connections[team].append(connection)
            
            # Clean up dead connections
            for team, conns in dead_connections.items():
                for conn in conns:
                    try:
                        self.active_connections[team].remove(conn)
                    except ValueError:
                        pass
    
    async def broadcast_to_channel(self, channel: str, message: dict):
        """Send message to all connections in a broadcast channel."""
        async with self.lock:
            connections = self.broadcasters.get(channel, set())
            dead_connections = []
            
            for connection in list(connections):
                try:
                    await connection.send_json(message)
                except Exception:
                    dead_connections.append(connection)
            
            # Clean up
            for conn in dead_connections:
                connections.discard(conn)
    
    def get_connection_count(self, team: Optional[str] = None) -> int:
        """Get number of active connections."""
        if team:
            return len(self.active_connections.get(team, []))
        return sum(len(conns) for conns in self.active_connections.values())

# Global connection manager
manager = ConnectionManager()
