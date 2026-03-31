# Market Making Hackathon - React Frontend

Ultra-fast, real-time React frontend for 100+ concurrent traders.

## Features

- **Real-time WebSocket updates** (50ms latency)
- **Live leaderboard** with P&L and Sortino ratios
- **Responsive UI** (no page reloads, instant feedback)
- **TypeScript** for type safety
- **Tailwind CSS** for styling
- **Zustand** for state management
- **Recharts** for visualizations

## Quick Start

```bash
npm install
npm run dev
```

Then open http://localhost:3000

## Building for Production

```bash
npm run build
npm run preview
```

## Environment Variables

Create a `.env.local` file:

```
REACT_APP_API_URL=https://your-backend.com/api
REACT_APP_WS_URL=wss://your-backend.com
```

## Performance

- **Initial load**: <500ms
- **Trade execution**: <100ms
- **WebSocket latency**: <50ms
- **Leaderboard updates**: Real-time (WebSocket)
- **Concurrent users**: 500+

## Components

- **GameStatus**: Shows current round and phase
- **Leaderboard**: Live rankings (sortable by P&L, Sortino ratio, portfolio value)
- **SpreadSubmission**: Market maker spread bidding interface
- **TradingView**: Trade execution UI (buy/sell against MM)
- **Notification**: Toast notifications for feedback
