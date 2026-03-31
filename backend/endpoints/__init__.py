"""__init__.py for endpoints."""

from .games import router as games_router
from .teams import router as teams_router
from .trades import router as trades_router
from .spreads import router as spreads_router

all_routers = [games_router, teams_router, trades_router, spreads_router]
