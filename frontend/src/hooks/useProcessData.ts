import { useQuery } from '@tanstack/react-query';
import { processDataService } from '@/services/process-data.service';

export function useProcessDataList(page: number = 1, perPage: number = 20, filters?: any) {
  return useQuery({
    queryKey: ['process-data', 'list', page, perPage, filters],
    queryFn: () => processDataService.getAll(page, perPage, filters),
    keepPreviousData: true,
  });
}

export function useLatestProcessData(limit: number = 10) {
  return useQuery({
    queryKey: ['process-data', 'latest', limit],
    queryFn: () => processDataService.getLatest(limit),
    refetchInterval: 30000,
  });
}

export function useTimeSeriesData(startDate: string, endDate: string, columns?: string[]) {
  return useQuery({
    queryKey: ['process-data', 'time-series', startDate, endDate, columns],
    queryFn: () => processDataService.getTimeSeries(startDate, endDate, columns),
    enabled: !!startDate && !!endDate,
  });
}
