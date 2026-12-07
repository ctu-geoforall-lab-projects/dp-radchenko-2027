from grass.tools import Tools
tools = Tools()

# Step 1: Import boundary.shp into the current project
tools.v_import(input="boundary.shp", output="boundary_imported", flags="-o")

# Step 2: Create a 50-meter buffer around the imported boundary polygons
tools.v_buffer(
    input="boundary_imported",
    output="bench_boundary_buffer",
    distance=50,
    type="area",
    flags="-t"
)

# Step 3: Calculate mean (average) elevation for each buffered polygon
# and upload the statistic to the vector attribute table
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    column_prefix="elev",
    method="average"
)
