from grass.tools import Tools

tools = Tools()

# Import the schools shapefile into the current mapset
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter (50 m x 50 m) buffers around each school point
tools.v_buffer(
    input="schools",
    type="point",
    distance=50,
    output="bench_school_buffers",
)
