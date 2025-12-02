import pandas as pd
import io

class PandasAnalyticsService:
    """Service for Pandas demo features"""

    def analyze_uploaded_csv(self, file) -> dict:
        """Perform exploratory data analysis on uploaded CSV"""
        try:
            # Read CSV
            df = pd.read_csv(file)
            
            # Basic info
            info_buffer = io.StringIO()
            df.info(buf=info_buffer)
            info_str = info_buffer.getvalue()
            
            # Statistics
            stats = df.describe().to_dict()
            
            # Data types
            dtypes = {col: str(dtype) for col, dtype in df.dtypes.items()}
            
            # Null counts
            nulls = df.isnull().sum().to_dict()
            
            # Correlations (only for numeric columns)
            numeric_df = df.select_dtypes(include=['number'])
            correlations = numeric_df.corr().to_dict() if len(numeric_df.columns) > 0 else {}
            
            # Preview
            preview = df.head(10).to_dict('records')
            
            return {
                'success': True,
                'shape': {'rows': df.shape[0], 'columns': df.shape[1]},
                'columns': df.columns.tolist(),
                'dtypes': dtypes,
                'nulls': nulls,
                'statistics': stats,
                'correlations': correlations,
                'preview': preview
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    def transform_dataframe(self, df: pd.DataFrame, operations: list) -> tuple:
        """Apply transformation pipeline to DataFrame
        
        operations: list of dict with 'type' and 'params'
        Example: [{'type': 'fillna', 'params': {'value': 0}}, {'type': 'dropna'}]
        """
        df_before = df.copy()
        df_after = df.copy()
        
        applied_operations = []
        
        try:
            for op in operations:
                op_type = op.get('type')
                params = op.get('params', {})
                
                if op_type == 'fillna':
                    df_after = df_after.fillna(**params)
                elif op_type == 'dropna':
                    df_after = df_after.dropna(**params)
                elif op_type == 'drop_duplicates':
                    df_after = df_after.drop_duplicates(**params)
                elif op_type == 'filter':
                    # Simple filter: column, operator, value
                    col = params.get('column')
                    operator = params.get('operator')
                    value = params.get('value')
                    
                    if operator == 'gt':
                        df_after = df_after[df_after[col] > value]
                    elif operator == 'lt':
                        df_after = df_after[df_after[col] < value]
                    elif operator == 'eq':
                        df_after = df_after[df_after[col] == value]
                
                applied_operations.append({'type': op_type, 'status': 'success'})
                
        except Exception as e:
            applied_operations.append({'type': op_type, 'status': 'failed', 'error': str(e)})
        
        report = {
            'before': {
                'shape': df_before.shape,
                'nulls': df_before.isnull().sum().to_dict()
            },
            'after': {
                'shape': df_after.shape,
                'nulls': df_after.isnull().sum().to_dict()
            },
            'operations': applied_operations
        }
        
        return df_after, report

    def generate_report(self, df: pd.DataFrame, config: dict) -> dict:
        """Generate aggregated report based on configuration
        
        config: {
            'groupby': ['column1'],
            'aggregations': {
                'column2': ['mean', 'sum'],
                'column3': ['count']
            }
        }
        """
        try:
            groupby_cols = config.get('groupby', [])
            aggregations = config.get('aggregations', {})
            
            if not groupby_cols or not aggregations:
                return {'success': False, 'error': 'Missing groupby or aggregations'}
            
            # Perform aggregation
            result = df.groupby(groupby_cols).agg(aggregations)
            
            # Flatten multi-level columns
            result.columns = ['_'.join(col).strip() for col in result.columns.values]
            result = result.reset_index()
            
            return {
                'success': True,
                'data': result.to_dict('records'),
                'shape': result.shape
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
