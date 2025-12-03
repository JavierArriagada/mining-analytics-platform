import api from './api';
import { LoginResponse } from '@/types/user.types';

export const authService = {
  login: async (credentials: any): Promise<LoginResponse> => {
    // Mock login for now until backend auth is fully ready (Phase 6)
    // But we can try to hit the endpoint if it exists
    // The backend Phase 2.1 didn't implement /auth/login yet (it's Phase 6)
    // So we will mock it here for Phase 3 development
    
    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 500));
    
    if (credentials.username === 'admin' && credentials.password === 'admin') {
      return {
        token: 'mock-jwt-token-admin',
        user: { id: 1, username: 'admin', role: 'admin', created_at: new Date().toISOString() }
      };
    }
    
    if (credentials.username === 'user' && credentials.password === 'user') {
      return {
        token: 'mock-jwt-token-user',
        user: { id: 2, username: 'user', role: 'user', created_at: new Date().toISOString() }
      };
    }
    
    throw new Error('Invalid credentials');
  },
  
  logout: () => {
    // Call backend logout if needed
  }
};
