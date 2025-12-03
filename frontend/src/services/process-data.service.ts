import api from './api';
import { MiningData, ProcessDataResponse } from '@/types/process-data.types';

export const processDataService = {
  getAll: async (page: number = 1, perPage: number = 20, filters?: any): Promise<ProcessDataResponse> => {
    const params = { page, per_page: perPage, ...filters };
    const response = await api.get<{ data: MiningData[], pagination: any }>('/process-data', { params });
    return { data: response.data.data, pagination: response.data.pagination };
  },

  getLatest: async (limit: number = 100): Promise<MiningData[]> => {
    const response = await api.get<{ data: MiningData[] }>(`/process-data/latest?limit=${limit}`);
    return response.data.data;
  },

  getTimeSeries: async (startDate: string, endDate: string, columns?: string[]): Promise<any[]> => {
    const params: any = { start_date: startDate, end_date: endDate };
    if (columns) params.columns = columns.join(',');
    
    const response = await api.get<{ data: any[] }>('/process-data/time-series', { params });
    return response.data.data;
  }
};
