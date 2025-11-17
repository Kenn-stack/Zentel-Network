# import pandas as pd
# import pytest
# from my_package.sla import calculate_sla  # adjust import path

# def test_sla_boundaries_and_escalation():
#     # One ticket within SLA boundary
#     df = pd.DataFrame({
#         'Ticket Open Time': [pd.Timestamp('2025-01-01 08:00:00')],
#         'Ticket Resp Time': [pd.Timestamp('2025-01-01 08:05:00')],
#         'Issue Res Time': [pd.Timestamp('2025-01-01 09:00:00')]
#     })

#     sla_df = calculate_sla(df)

#     # Check response SLA
#     assert sla_df['response_sla_pass'].iloc[0] == True

#     # Check resolution SLA boundary (1 hour)
#     assert sla_df['resolution_sla_pass'].iloc[0] == True

#     # Check category assignment
#     assert sla_df['resolution_category'].iloc[0] == 'Fair'


# def test_escalation_true():
#     df = pd.DataFrame({
#         'Ticket Open Time': [pd.Timestamp('2025-01-01 08:00:00')],
#         'Issue Res Time': [pd.Timestamp('2025-01-01 11:01:00')]  # 181 minutes
#     })

#     sla_df = calculate_sla(df)

#     assert sla_df['escalation'].iloc[0] == True
