import api from './api';

export const analyticsService = {
  getOperations: async () => {
    const response = await api.get('/analytics/operations');
    return response.data.data;
  },

  exploreCsv: async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await api.post('/analytics/explore', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data.data;
  },

  transformData: async (dataframe: any[], operations: any[]) => {
    const response = await api.post('/analytics/transform', {
      dataframe,
      operations,
    });
    return response.data.data;
  },

  generateReport: async (dataframe: any[], config: any) => {
    const response = await api.post('/analytics/report', {
      dataframe,
      config,
    });
    return response.data.data;
  },
};
