import api from './api';
import { KPIDashboard, KPITrendPoint } from '@/types/kpi.types';

export const kpiService = {
  getDashboard: async (period: string = '24h'): Promise<KPIDashboard> => {
    const response = await api.get<{ data: KPIDashboard }>(`/kpis/dashboard?period=${period}`);
    return response.data.data;
  },

  getTrends: async (kpiType: string, days: number = 30): Promise<KPITrendPoint[]> => {
    const response = await api.get<{ data: KPITrendPoint[] }>(`/kpis/trends/${kpiType}?days=${days}`);
    return response.data.data;
  }
};
