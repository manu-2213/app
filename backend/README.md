"""
Market Making Hackathon - FastAPI Backend

A high-performance backend for handling 100+ concurrent traders with:
- Real-time WebSocket updates for leaderboards and trades
- Optimized indexed Supabase queries (not full table scans)
- Async/concurrent trade execution
- 10x faster than Streamlit

Quick Start:
1. cp .env.example .env
2. Update .env with your Supabase credentials
3. pip install -r requirements.txt
4. python -m uvicorn main:app --reload

Performance Targets:
- Trade execution: <200ms
- Leaderboard update: <100ms
- WebSocket round-trip: <50ms
- Max concurrent users: 100-1000+
- Trades per round: 1000s without slowdown
"""
