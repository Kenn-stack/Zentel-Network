import pandas as pd
import json
from pathlib import Path


base_url = Path(__file__).resolve().parent.parent / 'data'
# csv_path = base_url.parent / 'videos' / 'zentel_network'


def load_csv(path):
    df = pd.read_csv(path)

    return df

  
  


def clean_and_merge_data(service_data_df, employee_df):
    service_data_df = service_data_df
    employee_df = employee_df

    service_data_df.columns = [col.strip().replace(" ", "_").lower() for col in service_data_df.columns]
    employee_df.columns = [col.strip().replace(" ", "_").lower() for col in employee_df.columns]

    '''Service Data Clean'''
    bad_values = ["", " ", "N/A", "NULL", "null", "-", "--", "0"]
    dt_cols = ['ticket_open_time', 'ticket_resp_time', 'issue_res_time', 'ticket_close_time']
    for c in dt_cols:
        service_data_df[c] = service_data_df[c].astype('string').str.strip()
        service_data_df[c] = service_data_df[c].replace(bad_values, pd.NA)
        service_data_df[c] = pd.to_datetime(
            service_data_df[c],
            format="%Y/%m/%d %H:%M:%S",
            errors="coerce")

    str_cols = ['report_id', 'report_channel', 'customer_name', 'state_key', 'operator']
    for c in str_cols:
        service_data_df[c] = service_data_df[c].astype('string').str.strip()

    cat_cols = ['fault_type', 'ticket_status', 'business_status']
    service_data_df[cat_cols] = service_data_df[cat_cols].astype('category')
  



    '''Employee Data Clean'''
    employee_df = employee_df.rename(columns={'empoyee_id':'employee_id', 'employee_name':'operator'})

    emp_str_cols = ['operator', 'manager']
    employee_df[emp_str_cols] = employee_df[emp_str_cols].astype('string')

    employee_df['designation'] = employee_df['designation'].astype('category')



    merged_df = service_data_df.merge(employee_df[['operator', 'manager']], on='operator', how='left')

    return merged_df




def compute_sla_metrics(df):
    service_data_df = df

    service_data_df['response_seconds'] = (service_data_df['ticket_resp_time'] - service_data_df['ticket_open_time']).dt.total_seconds()
    service_data_df['resolution_minutes'] = (service_data_df['issue_res_time'] - service_data_df['ticket_open_time']).dt.total_seconds() // 60
    service_data_df['response_sla_pass'] = (service_data_df['response_seconds'].apply(lambda x: 'PASS' if x <= 10.0 else 'FAIL')).astype('category')
    service_data_df['resolution_sla_pass'] = (service_data_df['resolution_minutes'].apply(lambda x: 'PASS' if x <= 180.0 else 'FAIL')).astype('category')
    service_data_df['resolution_category'] = (service_data_df['resolution_minutes'].apply(lambda x: 'EXCELLENT' if 0 <= x <= 30.0 
                                                                                          else ('GOOD' if 30.0 < x <= 60.0 
                                                                                                else ('FAIR' if 60.0 < x <= 180.0 else 'CRITICAL')))).astype('category')
    return service_data_df




def weekly_kpi(df):
    df['week'] = df['ticket_open_time'].dt.to_period('W')
    
    # print('total_non_empty_rows: ', df['resolution_sla_pass'].notna().sum())
    # print('no_of_passes: ', df[df['resolution_sla_pass'] == 'PASS'].sum())
    # print('total_non_empty_rows: ', df['resolution_minutes'].notna().sum())
    
    
    weekly_df = df.groupby('week').agg(
        avg_resp_time=('response_seconds', 'mean'),
        avg_res_time=('resolution_minutes', 'mean'),
        percent_resp_sla_pass=('response_sla_pass', lambda x: ((x == 'PASS').sum()) / (len(x)) * 100),
        percent_res_sla_pass=('resolution_sla_pass', lambda x: ((x == 'PASS').sum()) / (len(x)) * 100),
        no_of_open_tickets=('business_status', lambda x: (x == 'Open').sum())   
    )

    weekly_df['avg_resp_time'] = weekly_df['avg_resp_time'].round(2)
    weekly_df['avg_res_time'] = weekly_df['avg_res_time'].round(2)
    weekly_df['percent_resp_sla_pass'] = weekly_df['percent_resp_sla_pass'].round(2)
    weekly_df['percent_res_sla_pass'] = weekly_df['percent_res_sla_pass'].round(2)

    
    weekly_df.to_csv(base_url / 'cleaned/weekly_kpis.csv', index=True)




def manager_employee_metrics(df):


    manager_operator_metrics_df = df.groupby(['manager', 'operator']).agg(
        no_of_tickets_handled=('report_id', 'count'),
        failed_sla_tickets=('resolution_sla_pass', lambda x: (x == 'FAIL').sum()),
        passed_sla_tickets=('resolution_sla_pass', lambda x: (x == 'PASS').sum()),
        avg_res_time=('resolution_minutes', 'mean'),
        percent_res_sla_pass=('resolution_sla_pass', lambda x: ((x == 'PASS').sum()) / (len(x)) * 100),
        no_of_open_tickets=('business_status', lambda x: (x == 'Open').sum())
    )

    manager_operator_metrics_df['avg_res_time'] = manager_operator_metrics_df['avg_res_time'].round(2)
    manager_operator_metrics_df['percent_res_sla_pass'] = manager_operator_metrics_df['percent_res_sla_pass'].round(2)

    manager_operator_metrics_df = manager_operator_metrics_df.sort_values('no_of_tickets_handled', ascending=False)

    json_output = (
    manager_operator_metrics_df
    .reset_index()          # manager, operator become columns
    .groupby('manager', group_keys=False)     # group by manager
    .apply(lambda g: g.drop(columns='manager').to_dict(orient='records'))
    .to_dict()
    )

    
    with open(base_url / "cleaned/manager_report.json", "w") as f:
        json.dump(json_output, f, indent=4)




def escalations(df):
    escalation_df = df[df['resolution_sla_pass'] == 'FAIL'][['report_id', 'operator', 'manager', 'resolution_sla_pass']]
    escalation_df.to_csv(base_url / 'cleaned/escalations.csv', index=False)





