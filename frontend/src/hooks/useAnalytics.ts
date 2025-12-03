import { useQuery, useMutation } from '@tanstack/react-query';
import { analyticsService } from '@/services/analytics.service';

export function useAnalyticsOperations() {
  return useQuery({
    queryKey: ['analytics', 'operations'],
    queryFn: analyticsService.getOperations,
  });
}

export function useExploreCsv() {
  return useMutation({
    mutationFn: analyticsService.exploreCsv,
  });
}

export function useTransformData() {
  return useMutation({
    mutationFn: ({ dataframe, operations }: { dataframe: any[]; operations: any[] }) =>
      analyticsService.transformData(dataframe, operations),
  });
}

export function useGenerateReport() {
  return useMutation({
    mutationFn: ({ dataframe, config }: { dataframe: any[]; config: any }) =>
      analyticsService.generateReport(dataframe, config),
  });
}
