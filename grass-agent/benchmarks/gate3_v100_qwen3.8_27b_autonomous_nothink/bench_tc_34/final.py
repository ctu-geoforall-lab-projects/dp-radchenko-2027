from grass.tools import Tools
tools = Tools()

# Calculate mean (average) elevation statistics from the elevation raster
# and upload them to the geology vector map's attribute table
# The task wants the output as bench_geology_elevation
# Since v.copy is not available, we use v.extract to create the output map
tools.v_extract(
    input="geology",
    output="bench_geology_elevation",
    type="area"
)

# Now calculate the average elevation statistics and upload to the new map
tools.v_rast_stats(
    map="bench_geology_elevation",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area"
)
