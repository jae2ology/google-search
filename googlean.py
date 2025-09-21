# program that shows how many users searched for 'Microsoft Internship' in the last 12 months

import pandas as pd
from pytrends.request import TrendReq
import matplotlib.pyplot as plt
import time

trending_topics = TrendReq(hl='en-US', tz=360)

# google search terms that will be analyzed
kw_list = ["Microsoft Internship"]

# stores a list of keywords that we are going to search
trending_topics.build_payload(kw_list, cat=0, timeframe='today 12-m')
time.sleep(5)

# interest over time
data = trending_topics.interest_over_time()
data = data.sort_values(by="Microsoft Internship", ascending = False)
data = data.head(10)
print(data)

print(f"------------------\n")

# interst by region
loc_data = trending_topics.interest_by_region()
loc_data = loc_data.sort_values(by="Microsoft Internship", ascending = False)
loc_data = loc_data.head(10)

print(loc_data)

print(f"---------------------\n")

visual = loc_data.reset_plot(x='geoName', y='Microsoft Internship', 
figsize=(10,5), kind = "bar")
plt.style.use('fivethirtyeight')
plt.show()

