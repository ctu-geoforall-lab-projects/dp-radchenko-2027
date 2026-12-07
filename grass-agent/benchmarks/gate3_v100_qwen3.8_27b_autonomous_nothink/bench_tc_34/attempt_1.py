from grass.tools import Tools
tools = Tools()

# Create output vector map by copying the input geology polygons
tools.v_copy(input="geology", output="bench_geology_elevation")

# Calculate mean (average) elevation statistics from the elevation raster
# and upload them to the new vector map's attribute table
tools.v_rast_stats(
    map="bench_geology_elevation",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area"
)
