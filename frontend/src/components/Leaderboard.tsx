import React, { useEffect, useState } from 'react';
import { useLeaderboardStore } from '../store';
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export const Leaderboard: React.FC = () => {
  const entries = useLeaderboardStore((state) => state.entries);
  const [sortBy, setSortBy] = useState<'portfolio' | 'pnl' | 'sortino'>('portfolio');

  const sorted = [...entries].sort((a, b) => {
    switch (sortBy) {
      case 'pnl':
        return b.pnl - a.pnl;
      case 'sortino':
        return (b.sortino_ratio || 0) - (a.sortino_ratio || 0);
      case 'portfolio':
      default:
        return b.portfolio_value - a.portfolio_value;
    }
  });

  return (
    <div className="w-full max-w-6xl mx-auto p-6">
      <div className="bg-white rounded-lg shadow">
        <div className="p-6 border-b">
          <h2 className="text-2xl font-bold mb-4">Leaderboard</h2>
          
          <div className="flex gap-4 mb-6">
            <button
              onClick={() => setSortBy('portfolio')}
              className={`px-4 py-2 rounded ${sortBy === 'portfolio' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
            >
              By Portfolio Value
            </button>
            <button
              onClick={() => setSortBy('pnl')}
              className={`px-4 py-2 rounded ${sortBy === 'pnl' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
            >
              By P&L
            </button>
            <button
              onClick={() => setSortBy('sortino')}
              className={`px-4 py-2 rounded ${sortBy === 'sortino' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
            >
              By Sortino Ratio
            </button>
          </div>

          {entries.length === 0 ? (
            <p className="text-gray-500">No teams yet</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-4 py-2 text-left">Rank</th>
                    <th className="px-4 py-2 text-left">Team</th>
                    <th className="px-4 py-2 text-right">Cash</th>
                    <th className="px-4 py-2 text-right">Portfolio</th>
                    <th className="px-4 py-2 text-right">P&L</th>
                    <th className="px-4 py-2 text-right">P&L %</th>
                    <th className="px-4 py-2 text-right">Sortino</th>
                    <th className="px-4 py-2 text-right">Positions</th>
                  </tr>
                </thead>
                <tbody>
                  {sorted.map((entry) => (
                    <tr key={entry.team} className="border-t hover:bg-gray-50">
                      <td className="px-4 py-2 font-bold">{entry.rank}</td>
                      <td className="px-4 py-2 font-semibold">{entry.team}</td>
                      <td className="px-4 py-2 text-right font-mono">£{entry.cash.toLocaleString('en-GB', { maximumFractionDigits: 2 })}</td>
                      <td className="px-4 py-2 text-right font-mono">£{entry.portfolio_value.toLocaleString('en-GB', { maximumFractionDigits: 2 })}</td>
                      <td className={`px-4 py-2 text-right font-mono ${entry.pnl >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                        £{entry.pnl.toLocaleString('en-GB', { maximumFractionDigits: 2 })}
                      </td>
                      <td className={`px-4 py-2 text-right font-mono ${entry.pnl_pct >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                        {entry.pnl_pct.toFixed(2)}%
                      </td>
                      <td className="px-4 py-2 text-right font-mono">{entry.sortino_ratio.toFixed(2)}</td>
                      <td className="px-4 py-2 text-right">{entry.positions_count}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Leaderboard;
