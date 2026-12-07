from grass.tools import Tools

tools = Tools()

# Import boundary.shp into the current project (mapset)
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around the buffered polygons
tools.v_buffer(
    input="bench_boundary",
    output="bench_boundary_buffer",
    type="area",
    distance=50,
)

# Calculate mean elevation per buffered polygon
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    column_prefix="elev",
    method=["average"],
)
