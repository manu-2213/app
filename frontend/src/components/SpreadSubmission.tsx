import React, { useState, useEffect } from 'react';
import api from '../api';
import { useGameStore, useNotificationStore } from '../store';

export const SpreadSubmission: React.FC<{ teamName: string }> = ({ teamName }) => {
  const [bid, setBid] = useState(95);
  const [ask, setAsk] = useState(105);
  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  const gameState = useGameStore();
  const notify = useNotificationStore();

  const handleSubmit = async () => {
    setLoading(true);
    try {
      await api.submitSpread(gameState.round, bid, ask);
      notify.show('Spread submitted successfully', 'success');
      setSubmitted(true);
    } catch (error: any) {
      notify.show(error.response?.data?.detail || 'Submission failed', 'error');
    } finally {
      setLoading(false);
    }
  };

  if (gameState.phase !== 'submit') {
    return (
      <div className="p-6 bg-yellow-50 border border-yellow-200 rounded">
        <p className="text-yellow-800">Spread submission is not active in the {gameState.phase} phase</p>
      </div>
    );
  }

  const spread = ask - bid;
  const midpoint = (bid + ask) / 2;

  return (
    <div className="w-full max-w-2xl mx-auto p-6">
      <div className="bg-white rounded-lg shadow">
        <div className="p-6">
          <h2 className="text-2xl font-bold mb-4">Submit Market Spreads</h2>

          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-2">Bid Price (£)</label>
              <input
                type="number"
                step="0.01"
                value={bid}
                onChange={(e) => setBid(parseFloat(e.target.value))}
                disabled={submitted || loading}
                className="w-full px-3 py-2 border border-gray-300 rounded"
              />
              <p className="text-xs text-gray-500 mt-1">Price at which you buy from traders</p>
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Ask Price (£)</label>
              <input
                type="number"
                step="0.01"
                value={ask}
                onChange={(e) => setAsk(parseFloat(e.target.value))}
                disabled={submitted || loading}
                className="w-full px-3 py-2 border border-gray-300 rounded"
              />
              <p className="text-xs text-gray-500 mt-1">Price at which you sell to traders</p>
            </div>

            <div className="p-4 bg-gray-50 rounded">
              <p className="text-sm font-semibold mb-2">Spread Analysis</p>
              <ul className="text-sm space-y-1">
                <li>Midpoint: £{midpoint.toFixed(2)}</li>
                <li>Spread Width: £{spread.toFixed(2)} ({((spread / midpoint) * 100).toFixed(2)}%)</li>
                <li className={spread < 5 ? 'text-green-600' : 'text-yellow-600'}>
                  {spread < 5 ? '✓ Tight spread - likely to be MM' : '⚠ Wide spread'}
                </li>
              </ul>
            </div>

            {submitted && (
              <div className="p-4 bg-green-50 border border-green-200 rounded">
                <p className="text-green-800">✓ Spread submitted</p>
              </div>
            )}

            <button
              onClick={handleSubmit}
              disabled={submitted || loading}
              className="w-full py-3 bg-blue-500 text-white rounded font-semibold hover:bg-blue-600 disabled:opacity-50"
            >
              {loading ? 'Submitting...' : submitted ? 'Submitted ✓' : 'Submit Spread'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SpreadSubmission;
