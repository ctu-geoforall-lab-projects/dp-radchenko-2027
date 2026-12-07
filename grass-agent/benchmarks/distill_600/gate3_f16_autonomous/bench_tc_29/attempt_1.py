from grass.tools import Tools

tools = Tools()

# Import the schools shapefile into the current mapset (overwrite any old copy)
tools.v_import(input="schools.shp", output="schools")

# Create 500 m buffers around each school point
tools.v_buffer(
    input="schools",
    type="point",
    distance=500,
    output="bench_school_buffers",
)
