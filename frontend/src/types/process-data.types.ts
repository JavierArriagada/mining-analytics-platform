export interface MiningData {
  id: number;
  timestamp: string;
  iron_feed: number;
  silica_feed: number;
  starch_flow: number;
  amina_flow: number;
  ore_pulp_flow: number;
  ore_pulp_pH: number;
  ore_pulp_density: number;
  flotation_column_01_air_flow: number;
  flotation_column_02_air_flow: number;
  flotation_column_03_air_flow: number;
  flotation_column_04_air_flow: number;
  flotation_column_05_air_flow: number;
  flotation_column_06_air_flow: number;
  flotation_column_07_air_flow: number;
  flotation_column_01_level: number;
  flotation_column_02_level: number;
  flotation_column_03_level: number;
  flotation_column_04_level: number;
  flotation_column_05_level: number;
  flotation_column_06_level: number;
  flotation_column_07_level: number;
  iron_concentrate: number;
  silica_concentrate: number;
  recovery: number;
}

export interface ProcessDataResponse {
  data: MiningData[];
  pagination: {
    page: number;
    per_page: number;
    total: number;
    pages: number;
  };
}
