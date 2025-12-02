import sys
import os
import pandas as pd
from datetime import datetime

# Add backend to path to import app
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app import create_app
from app.extensions import db
from app.models.mining import MiningData
from app.models.user import User

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw_data.csv')

def seed_database():
    app = create_app('development')
    with app.app_context():
        print("Creating tables...")
        db.create_all()
        
        # Seed Users
        if not User.query.filter_by(username='admin').first():
            print("Creating admin user...")
            admin = User(username='admin', role='admin')
            admin.set_password('admin')
            db.session.add(admin)
            
        if not User.query.filter_by(username='user').first():
            print("Creating regular user...")
            user = User(username='user', role='user')
            user.set_password('user')
            db.session.add(user)
        
        db.session.commit()

        # Seed Mining Data
        if os.path.exists(DATA_FILE):
            print(f"Loading data from {DATA_FILE}...")
            df = pd.read_csv(DATA_FILE)
            
            # Limit rows for dev speed
            df = df.head(100) 
            
            records = []
            for _, row in df.iterrows():
                # Parse date - assuming format in CSV, adjust as needed
                # The mock data uses YYYY-MM-DD HH:MM:SS
                try:
                    ts = datetime.strptime(row['date'], '%Y-%m-%d %H:%M:%S')
                except ValueError:
                    # Try another format if needed, or skip
                    continue
                    
                record = MiningData(
                    timestamp=ts,
                    iron_feed=row.get('iron_feed'),
                    silica_feed=row.get('silica_feed'),
                    starch_flow=row.get('starch_flow'),
                    amina_flow=row.get('amina_flow'),
                    ore_pulp_flow=row.get('ore_pulp_flow'),
                    ore_pulp_ph=row.get('ore_pulp_ph'),
                    ore_pulp_density=row.get('ore_pulp_density'),
                    flotation_column_01_air_flow=row.get('flotation_column_01_air_flow'),
                    flotation_column_01_level=row.get('flotation_column_01_level'),
                    flotation_column_02_air_flow=row.get('flotation_column_02_air_flow'),
                    flotation_column_02_level=row.get('flotation_column_02_level'),
                    flotation_column_03_air_flow=row.get('flotation_column_03_air_flow'),
                    flotation_column_03_level=row.get('flotation_column_03_level'),
                    flotation_column_04_air_flow=row.get('flotation_column_04_air_flow'),
                    flotation_column_04_level=row.get('flotation_column_04_level'),
                    flotation_column_05_air_flow=row.get('flotation_column_05_air_flow'),
                    flotation_column_05_level=row.get('flotation_column_05_level'),
                    flotation_column_06_air_flow=row.get('flotation_column_06_air_flow'),
                    flotation_column_06_level=row.get('flotation_column_06_level'),
                    flotation_column_07_air_flow=row.get('flotation_column_07_air_flow'),
                    flotation_column_07_level=row.get('flotation_column_07_level'),
                    iron_concentrate=row.get('iron_concentrate'),
                    silica_concentrate=row.get('silica_concentrate'),
                    # Calculate simple recovery KPI: (Concentrate Grade * (Feed Grade - Tailing Grade)) / (Feed Grade * (Concentrate Grade - Tailing Grade))
                    # But we don't have tailing grade in this row directly, so we'll just use a placeholder calc
                    recovery=(row.get('iron_concentrate', 0) / row.get('iron_feed', 1)) * 100 if row.get('iron_feed') else 0
                )
                records.append(record)
            
            # Bulk insert
            try:
                db.session.bulk_save_objects(records)
                db.session.commit()
                print(f"Inserted {len(records)} mining data records.")
            except Exception as e:
                db.session.rollback()
                print(f"Error inserting data: {e}")
        else:
            print("Data file not found. Run download_dataset.py first.")

if __name__ == "__main__":
    seed_database()
