import axios, { AxiosInstance } from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';
const WS_BASE_URL = process.env.REACT_APP_WS_URL || 'ws://localhost:8000';

class APIClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: 10000,
    });

    // Add auth token to requests if available
    this.client.interceptors.request.use((config) => {
      const token = localStorage.getItem('auth_token');
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });
  }

  // Game endpoints
  async getGameState() {
    const res = await this.client.get('/game/state');
    return res.data;
  }

  async transitionPhase(phase: string, truePrices?: Record<string, number>) {
    const res = await this.client.post('/game/state/transition', {
      phase,
      true_prices: truePrices,
    });
    return res.data;
  }

  async getGameStats() {
    const res = await this.client.get('/game/stats');
    return res.data;
  }

  // Teams endpoints
  async getTeams() {
    const res = await this.client.get('/teams');
    return res.data;
  }

  async joinTeam(teamName: string) {
    const res = await this.client.post('/teams', { name: teamName });
    return res.data;
  }

  // Spreads endpoints
  async submitSpread(round: number, bid: number, ask: number) {
    const res = await this.client.post('/spreads/submit', {
      round,
      bid,
      ask,
    });
    return res.data;
  }

  async getSpreads(round: number) {
    const res = await this.client.get(`/spreads?round_num=${round}`);
    return res.data;
  }

  // Trades endpoints
  async executeTrade(round: number, stock: string, price: number, qty: number, side: 'buy' | 'sell') {
    const res = await this.client.post('/trades/execute', {
      round,
      stock,
      price,
      qty,
      side,
    });
    return res.data;
  }

  async getTradeLog(round: number) {
    const res = await this.client.get(`/trades/log?round_num=${round}`);
    return res.data;
  }

  async getLeaderboard(round: number) {
    const res = await this.client.get(`/trades/leaderboard?round_num=${round}`);
    return res.data;
  }
}

export const api = new APIClient();

// WebSocket connection manager
export class WebSocketManager {
  private ws: WebSocket | null = null;
  private url: string;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private listeners: Map<string, Set<(data: any) => void>> = new Map();

  constructor(endpoint: string) {
    this.url = `${WS_BASE_URL}${endpoint}`;
  }

  connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.url);

        this.ws.onopen = () => {
          console.log('WebSocket connected:', this.url);
          this.reconnectAttempts = 0;
          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            const type = data.type || 'message';
            
            // Emit to listeners
            if (this.listeners.has(type)) {
              this.listeners.get(type)?.forEach(cb => cb(data));
            }
          } catch (e) {
            console.error('Failed to parse WebSocket message:', e);
          }
        };

        this.ws.onerror = (error) => {
          console.error('WebSocket error:', error);
          reject(error);
        };

        this.ws.onclose = () => {
          console.log('WebSocket disconnected');
          this.handleDisconnect();
        };
      } catch (error) {
        reject(error);
      }
    });
  }

  private handleDisconnect() {
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      this.reconnectAttempts++;
      const delay = Math.min(1000 * Math.pow(2, this.reconnectAttempts), 30000);
      console.log(`Attempting to reconnect in ${delay}ms...`);
      setTimeout(() => this.connect().catch(console.error), delay);
    }
  }

  on(type: string, callback: (data: any) => void) {
    if (!this.listeners.has(type)) {
      this.listeners.set(type, new Set());
    }
    this.listeners.get(type)?.add(callback);
  }

  off(type: string, callback: (data: any) => void) {
    this.listeners.get(type)?.delete(callback);
  }

  send(message: any) {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(message));
    } else {
      console.warn('WebSocket not ready');
    }
  }

  close() {
    if (this.ws) {
      this.ws.close();
    }
  }

  isConnected(): boolean {
    return this.ws?.readyState === WebSocket.OPEN;
  }
}

export default api;
