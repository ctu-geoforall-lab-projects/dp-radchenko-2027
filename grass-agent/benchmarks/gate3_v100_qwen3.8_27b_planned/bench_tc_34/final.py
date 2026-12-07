from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to the output name
tools.g_copy(vector="geology,bench_geology_elevation")

# Calculate mean (average) elevation per polygon and upload to the vector attribute table
tools.v_rast_stats(
    map="bench_geology_elevation",
    raster="elevation",
    column_prefix="elev",
    method="average"
)
