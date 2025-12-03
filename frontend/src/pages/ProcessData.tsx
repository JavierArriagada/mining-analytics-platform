import { useState } from 'react';
import { useProcessDataList } from '@/hooks/useProcessData';
import { ProcessDataTable } from '@/components/features/process-data/ProcessDataTable';
import { ProcessDataFilters } from '@/components/features/process-data/ProcessDataFilters';

export default function ProcessData() {
  const [page, setPage] = useState(1);
  const [filters, setFilters] = useState({});

  const { data, isLoading } = useProcessDataList(page, 20, filters);

  const handleFilter = (newFilters: any) => {
    setFilters(newFilters);
    setPage(1);
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold tracking-tight">Process Data</h1>
      </div>

      <ProcessDataFilters onFilter={handleFilter} />

      <ProcessDataTable
        data={data?.data || []}
        pagination={data?.pagination || { page: 1, per_page: 20, total: 0, pages: 0 }}
        isLoading={isLoading}
        onPageChange={setPage}
      />
    </div>
  );
}
