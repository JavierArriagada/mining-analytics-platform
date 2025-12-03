import { ReactNode } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { ArrowUp, ArrowDown, Minus } from 'lucide-react';
import { cn } from '@/utils/cn';

interface KPICardProps {
  title: string;
  value: number;
  unit: string;
  trend?: 'up' | 'down' | 'stable';
  trendValue?: number;
  status?: 'good' | 'warning' | 'critical';
  icon?: ReactNode;
  isLoading?: boolean;
}

export function KPICard({
  title,
  value,
  unit,
  trend,
  trendValue,
  status = 'good',
  icon,
  isLoading,
}: KPICardProps) {
  if (isLoading) {
    return (
      <Card className="animate-pulse">
        <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
          <div className="h-4 w-24 bg-gray-200 rounded"></div>
          <div className="h-4 w-4 bg-gray-200 rounded"></div>
        </CardHeader>
        <CardContent>
          <div className="h-8 w-16 bg-gray-200 rounded mb-2"></div>
          <div className="h-4 w-32 bg-gray-200 rounded"></div>
        </CardContent>
      </Card>
    );
  }

  const statusColors = {
    good: 'text-success',
    warning: 'text-warning',
    critical: 'text-error',
  };

  const trendIcons = {
    up: ArrowUp,
    down: ArrowDown,
    stable: Minus,
  };

  const TrendIcon = trend ? trendIcons[trend] : null;

  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
        <CardTitle className="text-sm font-medium text-gray-500">
          {title}
        </CardTitle>
        {icon && <div className="text-gray-400">{icon}</div>}
      </CardHeader>
      <CardContent>
        <div className="text-2xl font-bold">
          {value?.toFixed(2)} <span className="text-sm font-normal text-gray-500">{unit}</span>
        </div>
        {trend && (
          <div className="flex items-center mt-1 text-xs">
            <span
              className={cn(
                'flex items-center font-medium mr-1',
                trend === 'up' ? 'text-success' : trend === 'down' ? 'text-error' : 'text-gray-500'
              )}
            >
              {TrendIcon && <TrendIcon className="h-3 w-3 mr-1" />}
              {trendValue}%
            </span>
            <span className="text-gray-500">vs last period</span>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
