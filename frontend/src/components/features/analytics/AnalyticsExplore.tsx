import { useState } from 'react';
import { useExploreCsv } from '@/hooks/useAnalytics';
import { Button } from '@/components/ui/Button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card';
import { Upload, FileText, AlertCircle } from 'lucide-react';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/Table';

interface AnalyticsExploreProps {
  onDataLoaded: (data: any) => void;
}

export function AnalyticsExplore({ onDataLoaded }: AnalyticsExploreProps) {
  const [file, setFile] = useState<File | null>(null);
  const { mutate: explore, isLoading, error, data } = useExploreCsv();

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = () => {
    if (file) {
      explore(file, {
        onSuccess: (data) => {
          onDataLoaded(data);
        },
      });
    }
  };

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>Upload Dataset</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex items-center gap-4">
            <div className="grid w-full max-w-sm items-center gap-1.5">
              <input
                type="file"
                accept=".csv"
                onChange={handleFileChange}
                className="flex w-full rounded-md border border-gray-300 bg-white px-3 py-2 text-sm text-gray-900 file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-gray-400 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-gray-950 disabled:cursor-not-allowed disabled:opacity-50"
              />
            </div>
            <Button onClick={handleUpload} disabled={!file || isLoading}>
              {isLoading ? 'Analyzing...' : 'Upload & Analyze'}
              {!isLoading && <Upload className="ml-2 h-4 w-4" />}
            </Button>
          </div>
          {error && (
            <div className="mt-4 flex items-center text-red-500 text-sm">
              <AlertCircle className="mr-2 h-4 w-4" />
              {(error as any).response?.data?.error || 'Error uploading file'}
            </div>
          )}
        </CardContent>
      </Card>

      {data && (
        <div className="grid gap-6 md:grid-cols-2">
          <Card>
            <CardHeader>
              <CardTitle>Dataset Info</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                <div className="flex justify-between">
                  <span className="text-gray-500">Rows</span>
                  <span className="font-medium">{data.shape[0]}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-500">Columns</span>
                  <span className="font-medium">{data.shape[1]}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-500">Missing Values</span>
                  <span className="font-medium">
                    {Object.values(data.missing_values).reduce((a: any, b: any) => a + b, 0) as number}
                  </span>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Columns</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="max-h-[200px] overflow-y-auto">
                <Table>
                  <TableHeader>
                    <TableRow>
                      <TableHead>Name</TableHead>
                      <TableHead>Type</TableHead>
                      <TableHead>Missing</TableHead>
                    </TableRow>
                  </TableHeader>
                  <TableBody>
                    {data.columns.map((col: string) => (
                      <TableRow key={col}>
                        <TableCell className="font-medium">{col}</TableCell>
                        <TableCell>{data.dtypes[col]}</TableCell>
                        <TableCell>{data.missing_values[col]}</TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  );
}
