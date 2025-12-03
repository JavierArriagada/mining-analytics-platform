import { useState } from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/Tabs';
import { AnalyticsExplore } from '@/components/features/analytics/AnalyticsExplore';
import { AnalyticsTransform } from '@/components/features/analytics/AnalyticsTransform';
import { Card, CardContent } from '@/components/ui/Card';

export default function Analytics() {
  const [activeTab, setActiveTab] = useState('explore');
  const [dataset, setDataset] = useState<any>(null);

  const handleDataLoaded = (data: any) => {
    setDataset(data);
    // Could automatically switch tab or show success message
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold tracking-tight">Analytics Studio</h1>
      </div>

      <Tabs value={activeTab} className="space-y-4">
        <TabsList>
          <TabsTrigger value="explore" activeValue={activeTab} onValueChange={setActiveTab}>
            Explore
          </TabsTrigger>
          <TabsTrigger value="transform" activeValue={activeTab} onValueChange={setActiveTab}>
            Transform
          </TabsTrigger>
          <TabsTrigger value="report" activeValue={activeTab} onValueChange={setActiveTab}>
            Report
          </TabsTrigger>
        </TabsList>

        <TabsContent value="explore" activeValue={activeTab}>
          <AnalyticsExplore onDataLoaded={handleDataLoaded} />
        </TabsContent>

        <TabsContent value="transform" activeValue={activeTab}>
          {dataset ? (
            <AnalyticsTransform dataset={dataset} onDataTransformed={handleDataLoaded} />
          ) : (
            <Card>
              <CardContent className="pt-6">
                <div className="text-center py-12 text-gray-500">
                  <p>Please upload a dataset in the Explore tab first.</p>
                </div>
              </CardContent>
            </Card>
          )}
        </TabsContent>

        <TabsContent value="report" activeValue={activeTab}>
          <Card>
            <CardContent className="pt-6">
              <div className="text-center py-12 text-gray-500">
                {dataset ? (
                  <p>Reporting tools coming soon...</p>
                ) : (
                  <p>Please upload a dataset in the Explore tab first.</p>
                )}
              </div>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
