import React from 'react';
import { useGameStore } from '../store';

export const GameStatus: React.FC = () => {
  const gameState = useGameStore();
  
  const phaseColors = {
    setup: 'bg-gray-100',
    submit: 'bg-blue-100',
    trade: 'bg-green-100',
    reveal: 'bg-yellow-100',
    complete: 'bg-purple-100',
  };

  return (
    <div className="w-full bg-white shadow">
      <div className="max-w-6xl mx-auto px-6 py-4 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold">Market Making Hackathon</h1>
          <p className="text-gray-600 mt-1">High-Performance Trading Platform</p>
        </div>
        
        <div className="text-right space-y-2">
          <div className={`px-4 py-2 rounded ${phaseColors[gameState.phase]}`}>
            <p className="text-xs font-semibold text-gray-600">Round {gameState.round} / 9</p>
            <p className="text-lg font-bold capitalize">{gameState.phase}</p>
          </div>
          
          {gameState.marketMaker && (
            <div className="text-sm">
              <p className="font-semibold">MM: {gameState.marketMaker}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default GameStatus;
