import { useState } from 'react';
import { Activity, Zap, Droplets, Gauge } from 'lucide-react';
import { useKPIDashboard, useKPITrends } from '@/hooks/useKPIs';
import { KPICard } from '@/components/charts/KPICard';
import { TimeSeriesChart } from '@/components/charts/TimeSeriesChart';
import { Button } from '@/components/ui/Button';

export default function Dashboard() {
  const [period, setPeriod] = useState('24h');
  const { data: kpis, isLoading: isLoadingKPIs } = useKPIDashboard(period);
  const { data: trends, isLoading: isLoadingTrends } = useKPITrends('recovery', 30);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold tracking-tight">Dashboard</h1>
        <div className="flex items-center space-x-2">
          <Button
            variant={period === '24h' ? 'primary' : 'outline'}
            size="sm"
            onClick={() => setPeriod('24h')}
          >
            24h
          </Button>
          <Button
            variant={period === '7d' ? 'primary' : 'outline'}
            size="sm"
            onClick={() => setPeriod('7d')}
          >
            7d
          </Button>
          <Button
            variant={period === '30d' ? 'primary' : 'outline'}
            size="sm"
            onClick={() => setPeriod('30d')}
          >
            30d
          </Button>
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <KPICard
          title="Recovery Rate"
          value={kpis?.recovery.value || 0}
          unit="%"
          icon={<Activity className="h-4 w-4" />}
          isLoading={isLoadingKPIs}
          trend="up"
          trendValue={2.5}
        />
        <KPICard
          title="Availability"
          value={kpis?.availability.value || 0}
          unit="%"
          icon={<Gauge className="h-4 w-4" />}
          isLoading={isLoadingKPIs}
          status="warning"
        />
        <KPICard
          title="Energy Consumption"
          value={kpis?.energy_consumption.value || 0}
          unit="kWh"
          icon={<Zap className="h-4 w-4" />}
          isLoading={isLoadingKPIs}
        />
        <KPICard
          title="Throughput (TPH)"
          value={kpis?.tph.value || 0}
          unit="t/h"
          icon={<Droplets className="h-4 w-4" />}
          isLoading={isLoadingKPIs}
        />
      </div>

      <div className="grid gap-4 md:grid-cols-1 lg:grid-cols-7">
        <div className="col-span-4">
          <TimeSeriesChart
            title="Recovery Trend"
            data={trends || []}
            series={[
              { key: 'value', name: 'Recovery %', color: '#1E40AF' }
            ]}
            isLoading={isLoadingTrends}
          />
        </div>
        <div className="col-span-3">
          {/* Placeholder for another chart or list */}
          <div className="rounded-lg border bg-white p-6 shadow-sm h-[400px]">
            <h3 className="font-semibold mb-4">Recent Alerts</h3>
            <div className="space-y-4">
              <div className="flex items-center p-3 bg-yellow-50 rounded-md border border-yellow-100">
                <div className="h-2 w-2 rounded-full bg-yellow-400 mr-3"></div>
                <div>
                  <p className="text-sm font-medium text-yellow-800">Low pH Detected</p>
                  <p className="text-xs text-yellow-600">Column 02 - 10 mins ago</p>
                </div>
              </div>
              <div className="flex items-center p-3 bg-red-50 rounded-md border border-red-100">
                <div className="h-2 w-2 rounded-full bg-red-400 mr-3"></div>
                <div>
                  <p className="text-sm font-medium text-red-800">Pump Failure</p>
                  <p className="text-xs text-red-600">Flotation Cell 05 - 1 hour ago</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
