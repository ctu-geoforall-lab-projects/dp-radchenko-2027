from grass.tools import Tools
tools = Tools()

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary")

# Create 50-meter buffer around the boundary
tools.v_buffer(input="boundary", output="bench_boundary_buffer", distance=50)

# Ensure an attribute table exists on the buffered vector before uploading stats
tools.v_db_addtable(map="bench_boundary_buffer", columns="cat integer")

# Calculate mean elevation for each buffered polygon and upload to the attribute table
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    column_prefix="elev",
    method="average",
    flags="c"
)
