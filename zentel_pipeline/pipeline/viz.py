import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from .etl import base_url

df = pd.read_csv(base_url / 'cleaned/weekly_kpis.csv')
df = df.set_index('week')
df_plot = df[['percent_resp_sla_pass', 'percent_res_sla_pass']] 
# Assuming df.index = group names
groups = df.index
categories = df_plot.columns

x = np.arange(len(groups))
width = 0.8 / len(categories)   # space bars based on number of categories

fig, ax = plt.subplots()

for i, cat in enumerate(categories):
    ax.bar(x + i*width, df[cat], width, label=cat)

ax.set_xticks(x + width*(len(categories)-1)/2)
ax.set_xticklabels(groups)

ax.set_ylabel("% Passed")
ax.set_title("Grouped Bar Chart of Weekly KPIs")
ax.legend()

plt.show()
