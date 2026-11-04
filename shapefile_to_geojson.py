import geopandas as gpd

# convert shape file to a geo dataframe
geo_df = gpd.read_file("data/boundary_dataset/cb_2024_06_tract_500k.shp")

# convert geo df to getjson
geo_df.to_file("data/boundaries.geojson", driver="GeoJSON")

print(geo_df["GEOIDFQ"].head(5))