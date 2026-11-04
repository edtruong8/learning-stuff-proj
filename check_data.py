from get_census_data import get_census_data
import geopandas as gpd


geo_df = gpd.read_file("data/boundary_dataset/cb_2024_06_tract_500k.shp")
census_data = get_census_data()

geo_df_mc = geo_df[geo_df["COUNTYFP"] == "053"]

# print(set(geo_df["GEOIDFQ"]))
# print(set(census_data["GEO_ID"]))

# print(set(geo_df["GEOIDFQ"]) == set(census_data["GEO_ID"]))

# print(len(set(geo_df_mc["GEOIDFQ"])))
# print(len(set(census_data["GEO_ID"])))
print(set(census_data["GEO_ID"]) - set(geo_df_mc["GEOIDFQ"]))
# print(set(geo_df_mc["GEOIDFQ"]) - set(census_data["GEO_ID"]))

print(census_data[census_data["GEO_ID"] == "1400000US06053990000"].to_string())

# conclusion: we have one more record in census_data, but it has no population. ignoring it
