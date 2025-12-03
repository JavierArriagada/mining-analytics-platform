import { useState } from 'react';
import { useAnalyticsOperations, useTransformData } from '@/hooks/useAnalytics';
import { Button } from '@/components/ui/Button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/Select'; // Need to implement Select
import { Input } from '@/components/ui/Input';
import { ArrowRight, Save } from 'lucide-react';

// Simple Select implementation for now since I didn't create a UI component for it yet
function SimpleSelect({ value, onChange, options, placeholder }: any) {
  return (
    <select
      className="flex h-10 w-full items-center justify-between rounded-md border border-gray-300 bg-white px-3 py-2 text-sm placeholder:text-gray-400 focus:outline-none focus:ring-2 focus:ring-primary disabled:cursor-not-allowed disabled:opacity-50"
      value={value}
      onChange={(e) => onChange(e.target.value)}
    >
      <option value="" disabled>{placeholder}</option>
      {options.map((opt: any) => (
        <option key={opt.value} value={opt.value}>{opt.label}</option>
      ))}
    </select>
  );
}

interface AnalyticsTransformProps {
  dataset: any;
  onDataTransformed: (data: any) => void;
}

export function AnalyticsTransform({ dataset, onDataTransformed }: AnalyticsTransformProps) {
  const { data: operations } = useAnalyticsOperations();
  const { mutate: transform, isLoading } = useTransformData();
  
  const [selectedOp, setSelectedOp] = useState('');
  const [params, setParams] = useState<any>({});

  const handleTransform = () => {
    if (!dataset || !selectedOp) return;

    const opConfig = {
      type: selectedOp,
      ...params
    };

    // Construct dataframe from dataset (simplified)
    // In a real app, we might send just the ID or the full data if small
    const df = dataset.data || []; // Assuming dataset has data array

    transform({ dataframe: df, operations: [opConfig] }, {
      onSuccess: (result) => {
        onDataTransformed(result);
      }
    });
  };

  if (!dataset) return null;

  const currentOp = operations?.find((op: any) => op.type === selectedOp);

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>Apply Transformation</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid gap-4 md:grid-cols-3 items-end">
            <div className="space-y-2">
              <label className="text-sm font-medium">Operation</label>
              <SimpleSelect
                value={selectedOp}
                onChange={setSelectedOp}
                options={operations?.map((op: any) => ({ value: op.type, label: op.description })) || []}
                placeholder="Select operation..."
              />
            </div>

            {currentOp?.params.map((param: string) => (
              <div key={param} className="space-y-2">
                <label className="text-sm font-medium capitalize">{param}</label>
                <Input
                  value={params[param] || ''}
                  onChange={(e) => setParams({ ...params, [param]: e.target.value })}
                  placeholder={`Enter ${param}`}
                />
              </div>
            ))}

            <Button onClick={handleTransform} disabled={!selectedOp || isLoading}>
              Apply
              <ArrowRight className="ml-2 h-4 w-4" />
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
