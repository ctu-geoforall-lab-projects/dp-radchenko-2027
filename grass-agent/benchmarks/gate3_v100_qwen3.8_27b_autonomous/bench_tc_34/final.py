from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to the required output name
tools.g_copy(vector="geology,bench_geology_elevation")

# Calculate the mean (average) elevation for each geology polygon
tools.v_rast_stats(
    map="bench_geology_elevation",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area"
)
