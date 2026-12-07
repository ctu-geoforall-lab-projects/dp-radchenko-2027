from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile
tools.v_import(input="boundary.shp", output="boundary")

# Create a 50-meter buffer around the boundary, transferring categories and attributes
tools.v_buffer(
    input="boundary",
    output="bench_boundary_buffer",
    distance=50,
    flags="t",
)

# Calculate mean elevation for each buffered polygon and upload to attribute table
tools.v_rast_stats(
    map="bench_boundary_buffer",
    raster="elevation",
    column_prefix="elev",
    method="average",
)
