# import pandas as pd
# import pytest
# from pipeline.ranking import 

# def test_manager_operator_performance_ranking_and_buckets():
#     enriched_df = pd.DataFrame({
#         'Operator': ['Alice', 'Bob', 'Charlie'],
#         'Tickets Resolved': [10, 5, 8],
#         'Avg Resolution Time': [30, 60, 45]
#     })

#     ranked = manager_operator_performance(enriched_df)

#     # Ensure correct order (descending by Tickets Resolved, ascending Avg Resolution Time as tiebreaker)
#     expected_order = ['Alice', 'Charlie', 'Bob']
#     assert list(ranked['Operator']) == expected_order

#     # Check classification buckets exist
#     assert 'performance_bucket' in ranked.columns
#     assert set(ranked['performance_bucket'].unique()).issubset({'High', 'Medium', 'Low'})
