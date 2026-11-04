# figuring out how to do stuff with the help of chat :|
import requests, pandas as pd, numpy as np
import os
from dotenv import load_dotenv

load_dotenv()

def get_census_data():

    api_key = os.getenv("CENSUS_API_KEY")
    p_get = "GEO_ID,B01003_001E,B19013_001E,B17001_001E,B17001_002E"
    p_for = "tract:*"
    p_in = "state:06%20county:053"

    request = requests.get(f"https://api.census.gov/data/2024/acs/acs5?get={p_get}&for={p_for}&in={p_in}&key={api_key}")

    data = request.json()

    df = pd.DataFrame(data[1:], columns=data[0])

    # rename B19013_001E to median_household_income
    df = df.rename(columns={"B19013_001E" : "median_household_income",
                            "B17001_001E" : "poverty_status_population",
                            "B17001_002E" : "poverty_population",
                            "B01003_001E" : "total_population"})


    # change variables to type int
    df["median_household_income"] = df["median_household_income"].astype('int')
    df["poverty_status_population"] = df["poverty_status_population"].astype('int')
    df["poverty_population"] = df["poverty_population"].astype('int')

    # we can see that error values are defaulting to -66666666, clean this data
    df["median_household_income"] = df["median_household_income"].replace(-666666666, np.nan)

    df["poverty_rate(%)"] = df["poverty_population"] / df["poverty_status_population"] * 100    

    # print(df.loc[
    #     df["poverty_status_population"] == 0,
    #     ["GEO_ID", "total_population", "poverty_status_population", "poverty_population"]
    # ])
    
    return df


