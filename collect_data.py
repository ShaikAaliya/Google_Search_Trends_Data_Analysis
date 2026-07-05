import pandas as pd
from pytrends.request import TrendReq
import time

pytrends = TrendReq(hl='en-US', tz=360)

keyword = "Cloud Computing"

print("Collecting Google Trends data...")

try:
    pytrends.build_payload([keyword], timeframe='today 12-m')
    time.sleep(5)

    interest = pytrends.interest_over_time()

    if not interest.empty:
        interest.reset_index(inplace=True)
        interest.to_csv("interest_over_time.csv", index=False)
        print("interest_over_time.csv saved successfully.")
    else:
        print("No interest over time data found.")

except Exception as e:
    print("Error collecting interest over time:")
    print(e)

try:
    time.sleep(20)

    pytrends.build_payload([keyword])
    region = pytrends.interest_by_region()

    if not region.empty:
        region.reset_index(inplace=True)
        region.to_csv("interest_by_region.csv", index=False)
        print("interest_by_region.csv saved successfully.")
    else:
        print("No regional data found.")

except Exception as e:
    print("Regional data could not be collected.")
    print(e)

print("Data collection completed.")