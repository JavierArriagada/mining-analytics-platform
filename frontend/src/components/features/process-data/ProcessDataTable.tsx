import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/Table';
import { Button } from '@/components/ui/Button';
import { Loading } from '@/components/ui/Loading';
import { MiningData } from '@/types/process-data.types';
import { ChevronLeft, ChevronRight } from 'lucide-react';

interface ProcessDataTableProps {
  data: MiningData[];
  pagination: {
    page: number;
    per_page: number;
    total: number;
    pages: number;
  };
  isLoading: boolean;
  onPageChange: (page: number) => void;
}

export function ProcessDataTable({
  data,
  pagination,
  isLoading,
  onPageChange,
}: ProcessDataTableProps) {
  if (isLoading) {
    return <Loading className="h-64" />;
  }

  return (
    <div className="space-y-4">
      <div className="rounded-md border bg-white">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Timestamp</TableHead>
              <TableHead>Iron Feed</TableHead>
              <TableHead>Silica Feed</TableHead>
              <TableHead>Starch Flow</TableHead>
              <TableHead>Amina Flow</TableHead>
              <TableHead>Ore Pulp Flow</TableHead>
              <TableHead>pH</TableHead>
              <TableHead>Density</TableHead>
              <TableHead>Recovery</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {data.length === 0 ? (
              <TableRow>
                <TableCell colSpan={9} className="text-center h-24">
                  No data found
                </TableCell>
              </TableRow>
            ) : (
              data.map((row) => (
                <TableRow key={row.id}>
                  <TableCell>{new Date(row.timestamp).toLocaleString()}</TableCell>
                  <TableCell>{row.iron_feed.toFixed(2)}</TableCell>
                  <TableCell>{row.silica_feed.toFixed(2)}</TableCell>
                  <TableCell>{row.starch_flow.toFixed(2)}</TableCell>
                  <TableCell>{row.amina_flow.toFixed(2)}</TableCell>
                  <TableCell>{row.ore_pulp_flow.toFixed(2)}</TableCell>
                  <TableCell>{row.ore_pulp_pH.toFixed(2)}</TableCell>
                  <TableCell>{row.ore_pulp_density.toFixed(2)}</TableCell>
                  <TableCell className="font-medium">{row.recovery.toFixed(2)}%</TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </div>

      <div className="flex items-center justify-between">
        <div className="text-sm text-gray-500">
          Page {pagination.page} of {pagination.pages} ({pagination.total} items)
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => onPageChange(pagination.page - 1)}
            disabled={pagination.page <= 1}
          >
            <ChevronLeft className="h-4 w-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            onClick={() => onPageChange(pagination.page + 1)}
            disabled={pagination.page >= pagination.pages}
          >
            <ChevronRight className="h-4 w-4" />
          </Button>
        </div>
      </div>
    </div>
  );
}
