import { useQuery } from '@tanstack/react-query';
import { kpiService } from '@/services/kpi.service';

export function useKPIDashboard(period: string = '24h') {
  return useQuery({
    queryKey: ['kpis', 'dashboard', period],
    queryFn: () => kpiService.getDashboard(period),
    refetchInterval: 30000, // Refresh every 30s
  });
}

export function useKPITrends(kpiType: string, days: number = 30) {
  return useQuery({
    queryKey: ['kpis', 'trends', kpiType, days],
    queryFn: () => kpiService.getTrends(kpiType, days),
    enabled: !!kpiType,
  });
}
