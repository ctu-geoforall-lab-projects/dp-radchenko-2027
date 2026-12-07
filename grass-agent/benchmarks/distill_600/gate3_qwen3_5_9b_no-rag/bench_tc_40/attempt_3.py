from grass.tools import Tools
import grass.script
tools = Tools()

# Determine unique connected components (clumps) in the lakes raster
# Using r.clump to identify connected regions
lake_clumps_raster = tools.r_clump(
    input="lakes",
    output="bench_lake_clumps"
)

# Convert the clumped raster to vector polygons using v.to.vector
# This reads a raster dataset and creates a vector polygon layer from unique values
lake_clumps_polygons = tools.v_to_vector(
    input="bench_lake_clumps",
    output="bench_lake_clump_polygon"
)
