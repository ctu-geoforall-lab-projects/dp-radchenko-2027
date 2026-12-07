from grass.tools import Tools

tools = Tools()

# Calculate mean elevation for each geology polygon.
# Inputs: geology (polygon), elevation (raster)
# Outputs: bench_geology_elevation (original geology map with new attribute columns added)
tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area",
    flags="c",
)
