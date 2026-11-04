from get_census_data import get_census_data
import geopandas as gpd
import pandas as pd


geo_df = gpd.read_file("data/boundary_dataset/cb_2024_06_tract_500k.shp")
census_data = get_census_data()

geo_df_mc = geo_df[geo_df["COUNTYFP"] == "053"]

# print(set(geo_df["GEOIDFQ"]))
# print(set(census_data["GEO_ID"]))

# print(set(geo_df["GEOIDFQ"]) == set(census_data["GEO_ID"]))

# print(len(set(geo_df_mc["GEOID"])))
# print(len(set(census_data["GEO_ID"])))
# print(set(census_data["GEO_ID"]) - set(geo_df_mc["GEOID"]))
# print(set(geo_df_mc["GEOID"]) - set(census_data["GEO_ID"]))

# print(census_data["GEO_ID"])

# print(census_data[census_data["GEO_ID"] == "1400000US06053990000"].to_string())

# conclusion: we have one more record in census_data, but it has no population. ignoring it
combined_data = pd.merge(left=geo_df_mc, right=census_data, left_on="GEOIDFQ", right_on="GEO_ID")
# print(combined_data["median_household_income"].isna().sum())
# print(combined_data[combined_data["median_household_income"].isna()][["GEOIDFQ", "NAME", "total_population"]])
combined_data.to_file("data/merged_data.geojson", driver="GeoJSON")
