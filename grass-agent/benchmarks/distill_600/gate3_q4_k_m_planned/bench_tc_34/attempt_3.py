from grass.tools import Tools

tools = Tools()

# Calculate mean elevation for each geology polygon.
# Inputs: geology (vector), elevation (raster)
# Outputs: bench_geology_elevation (updated geology vector map with new columns)
tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area",
    flags="c",
)
