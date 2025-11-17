from .etl import load_csv, clean_and_merge_data, compute_sla_metrics, weekly_kpi, manager_employee_metrics, escalations
from pathlib import Path


base_url = Path(__file__).resolve().parent.parent / 'data'
# csv_path = base_url.parent / 'data' / 'cleaned'


class ZentelETL:
    def run(self):
        employee_df = load_csv(base_url / 'original/employee.csv')
        service_data_df = load_csv(base_url / 'original/service_data.csv')
        clean_data = clean_and_merge_data(service_data_df, employee_df)
        transformed_data = compute_sla_metrics(clean_data)
        weekly_kpi(transformed_data)
        manager_employee_metrics(transformed_data)
        escalations(transformed_data)
        
        
ZentelETL().run()        