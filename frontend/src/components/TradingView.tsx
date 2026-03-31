import React, { useState, useEffect } from 'react';
import api from '../api';
import { useGameStore, useNotificationStore } from '../store';

interface TradingViewProps {
  teamName?: string;
}

export const TradingView: React.FC<TradingViewProps> = ({ teamName }) => {
  const [stock, setStock] = useState('stock_1');
  const [price, setPrice] = useState(100);
  const [qty, setQty] = useState(10);
  const [side, setSide] = useState<'buy' | 'sell'>('buy');
  const [loading, setLoading] = useState(false);
  const [spreads, setSpreads] = useState<Record<string, any>>({});
  
  const gameState = useGameStore();
  const notify = useNotificationStore();

  useEffect(() => {
    loadSpreads();
    const interval = setInterval(loadSpreads, 2000);
    return () => clearInterval(interval);
  }, [gameState.round]);

  const loadSpreads = async () => {
    try {
      const data = await api.getSpreads(gameState.round);
      setSpreads(data);
    } catch (e) {
      console.error('Failed to load spreads:', e);
    }
  };

  const handleTrade = async () => {
    setLoading(true);
    try {
      await api.executeTrade(gameState.round, stock, price, qty, side);
      notify.show(`${side.toUpperCase()} ${qty} ${stock} at £${price}`, 'success');
      setQty(10);
    } catch (error: any) {
      notify.show(error.response?.data?.detail || 'Trade failed', 'error');
    } finally {
      setLoading(false);
    }
  };

  if (gameState.phase !== 'trade') {
    return (
      <div className="p-6 bg-yellow-50 border border-yellow-200 rounded">
        <p className="text-yellow-800">Trading is not active in the {gameState.phase} phase</p>
      </div>
    );
  }

  const mmSpread = spreads[gameState.marketMaker || ''] || { bid: 0, ask: 0 };

  return (
    <div className="w-full max-w-2xl mx-auto p-6">
      <div className="bg-white rounded-lg shadow">
        <div className="p-6">
          <h2 className="text-2xl font-bold mb-6">Trading</h2>

          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-2">Stock</label>
              <select
                value={stock}
                onChange={(e) => setStock(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded"
              >
                {['stock_1', 'stock_2', 'stock_3', 'stock_4', 'stock_5', 'stock_6', 'stock_7', 'stock_8', 'stock_9'].map((s) => (
                  <option key={s} value={s}>{s}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Side</label>
              <div className="flex gap-4">
                <button
                  onClick={() => setSide('buy')}
                  className={`px-4 py-2 rounded font-semibold ${
                    side === 'buy' ? 'bg-green-500 text-white' : 'bg-gray-200'
                  }`}
                >
                  BUY
                </button>
                <button
                  onClick={() => setSide('sell')}
                  className={`px-4 py-2 rounded font-semibold ${
                    side === 'sell' ? 'bg-red-500 text-white' : 'bg-gray-200'
                  }`}
                >
                  SELL
                </button>
              </div>
            </div>

            {gameState.marketMaker && (
              <div className="p-4 bg-blue-50 rounded border border-blue-200">
                <p className="text-sm font-semibold mb-2">Market Maker: {gameState.marketMaker}</p>
                <p>
                  {side === 'buy' 
                    ? `Buy at MM ask: £${mmSpread.ask}` 
                    : `Sell at MM bid: £${mmSpread.bid}`}
                </p>
              </div>
            )}

            <div>
              <label className="block text-sm font-medium mb-2">Price (£)</label>
              <input
                type="number"
                value={price}
                onChange={(e) => setPrice(parseFloat(e.target.value))}
                disabled={!!gameState.marketMaker}
                className="w-full px-3 py-2 border border-gray-300 rounded"
              />
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Quantity</label>
              <input
                type="number"
                value={qty}
                onChange={(e) => setQty(Math.max(1, parseInt(e.target.value)))}
                className="w-full px-3 py-2 border border-gray-300 rounded"
              />
            </div>

            <button
              onClick={handleTrade}
              disabled={loading}
              className="w-full py-3 bg-blue-500 text-white rounded font-semibold hover:bg-blue-600 disabled:opacity-50"
            >
              {loading ? 'Executing...' : `Execute ${side.toUpperCase()}`}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TradingView;
