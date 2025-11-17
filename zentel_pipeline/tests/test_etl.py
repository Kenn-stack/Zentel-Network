# import pandas as pd
# import pytest
# from pipeline.etl import clean_tickets, enrich_tickets  # adjust import path

# def test_clean_tickets_datetime_and_missing_operator():
#     # Sample DataFrame with string datetime fields and missing operator
#     df = pd.DataFrame({
#         'Ticket Open Time': ['2025-01-01 08:00:00'],
#         'Ticket Resp Time': ['2025-01-01 08:05:00'],
#         'Issue Res Time': ['2025-01-01 09:00:00'],
#         'Ticket Close Time': ['2025-01-01 09:30:00'],
#         'Operator': [None]
#     })

#     cleaned = clean_tickets(df)
    
#     # Assert datetime types
#     for col in ['Ticket Open Time', 'Ticket Resp Time', 'Issue Res Time', 'Ticket Close Time']:
#         assert pd.api.types.is_datetime64_any_dtype(cleaned[col])



# def test_enrich_tickets_left_join():
   

    
