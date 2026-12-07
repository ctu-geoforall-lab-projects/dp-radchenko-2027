from grass.tools import Tools
tools = Tools()

# Set the computational region to match the 'geology' raster
with grass.script.RegionManager():
    tools.g_region(raster="geology")

# Calculate univariate statistics for the 'geology' vector map using the 'elevation' raster
tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area"
)

# Rename the attribute column to 'mean_elevation'
tools.v_db_renamecolumn(
    map="geology",
    column="elev_average",
    new="mean_elevation"
)

# Output the final vector map with the mean elevation statistics
tools.v_out_ogr(
    input="geology",
    output="bench_geology_elevation",
    format="ESRI_Shapefile"
)
