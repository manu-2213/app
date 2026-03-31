import { create } from 'zustand';

interface GameState {
  round: number;
  phase: 'setup' | 'submit' | 'trade' | 'reveal' | 'complete';
  marketMaker: string | null;
  gameOver: boolean;
  setGameState: (state: Partial<GameState>) => void;
}

export const useGameStore = create<GameState>((set) => ({
  round: 1,
  phase: 'setup',
  marketMaker: null,
  gameOver: false,
  setGameState: (state) => set(state),
}));

interface UserState {
  teamName: string | null;
  sessionId: string | null;
  isAdmin: boolean;
  setTeam: (teamName: string, sessionId: string) => void;
  setAdmin: (isAdmin: boolean) => void;
  logout: () => void;
}

export const useUserStore = create<UserState>((set) => ({
  teamName: localStorage.getItem('teamName') || null,
  sessionId: localStorage.getItem('sessionId') || null,
  isAdmin: false,
  setTeam: (teamName, sessionId) => {
    localStorage.setItem('teamName', teamName);
    localStorage.setItem('sessionId', sessionId);
    set({ teamName, sessionId });
  },
  setAdmin: (isAdmin) => set({ isAdmin }),
  logout: () => {
    localStorage.removeItem('teamName');
    localStorage.removeItem('sessionId');
    set({ teamName: null, sessionId: null, isAdmin: false });
  },
}));

interface LeaderboardEntry {
  rank: number;
  team: string;
  cash: number;
  portfolio_value: number;
  pnl: number;
  pnl_pct: number;
  sortino_ratio: number;
  positions_count: number;
}

interface LeaderboardState {
  entries: LeaderboardEntry[];
  lastUpdate: number;
  setLeaderboard: (entries: LeaderboardEntry[]) => void;
}

export const useLeaderboardStore = create<LeaderboardState>((set) => ({
  entries: [],
  lastUpdate: 0,
  setLeaderboard: (entries) => set({ entries, lastUpdate: Date.now() }),
}));

interface NotificationState {
  message: string | null;
  type: 'success' | 'error' | 'info' | 'warning';
  show: (message: string, type: 'success' | 'error' | 'info' | 'warning') => void;
  clear: () => void;
}

export const useNotificationStore = create<NotificationState>((set) => ({
  message: null,
  type: 'info',
  show: (message, type) => {
    set({ message, type });
    setTimeout(() => set({ message: null }), 5000);
  },
  clear: () => set({ message: null }),
}));
