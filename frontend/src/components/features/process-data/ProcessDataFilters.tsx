import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { Card, CardContent } from '@/components/ui/Card';

interface FilterValues {
  start_date: string;
  end_date: string;
}

interface ProcessDataFiltersProps {
  onFilter: (filters: FilterValues) => void;
}

export function ProcessDataFilters({ onFilter }: ProcessDataFiltersProps) {
  const { register, handleSubmit } = useForm<FilterValues>();

  return (
    <Card className="mb-6">
      <CardContent className="pt-6">
        <form onSubmit={handleSubmit(onFilter)} className="flex flex-wrap gap-4 items-end">
          <div className="w-full sm:w-auto">
            <Input
              type="date"
              label="Start Date"
              {...register('start_date')}
            />
          </div>
          <div className="w-full sm:w-auto">
            <Input
              type="date"
              label="End Date"
              {...register('end_date')}
            />
          </div>
          <Button type="submit">Apply Filters</Button>
        </form>
      </CardContent>
    </Card>
  );
}
