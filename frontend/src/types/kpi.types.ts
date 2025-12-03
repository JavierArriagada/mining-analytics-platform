export interface KPIData {
  value: number;
  unit: string;
  period: {
    start: string;
    end: string;
  };
}

export interface KPIDashboard {
  recovery: KPIData;
  availability: KPIData;
  energy_consumption: KPIData;
  tph: KPIData;
}

export interface KPITrendPoint {
  timestamp: string;
  value: number;
}
