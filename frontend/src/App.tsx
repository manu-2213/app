import React, { useEffect } from 'react';
import { GameStatus, Leaderboard, TradingView, SpreadSubmission, Notification } from './components';
import { useGameStore, useUserStore } from './store';
import { api, WebSocketManager } from './api';

function App() {
  const gameState = useGameStore();
  const userState = useUserStore();
  const wsManager = React.useRef<WebSocketManager | null>(null);

  useEffect(() => {
    // Load game state on mount
    const loadGameState = async () => {
      try {
        const state = await api.getGameState();
        gameState.setGameState({
          round: state.round,
          phase: state.phase,
          marketMaker: state.market_maker,
          gameOver: state.game_over,
        });
      } catch (e) {
        console.error('Failed to load game state:', e);
      }
    };

    loadGameState();
    const interval = setInterval(loadGameState, 5000);
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    // Connect WebSocket for real-time updates
    if (userState.teamName) {
      wsManager.current = new WebSocketManager(`/ws/trades/leaderboard?team=${userState.teamName}`);
      wsManager.current.connect().catch(console.error);

      return () => wsManager.current?.close();
    }
  }, [userState.teamName]);

  return (
    <div className="min-h-screen bg-gray-50">
      <GameStatus />
      
      <div className="max-w-6xl mx-auto py-8">
        {gameState.phase === 'submit' && userState.teamName && (
          <div className="mb-8">
            <SpreadSubmission teamName={userState.teamName} />
          </div>
        )}

        {gameState.phase === 'trade' && userState.teamName && (
          <div className="mb-8">
            <TradingView teamName={userState.teamName} />
          </div>
        )}

        <div className="mb-8">
          <Leaderboard />
        </div>
      </div>

      <Notification />
    </div>
  );
}

export default App;
