from grass.tools import Tools

tools = Tools()

# Import the schools shapefile into the current working mapset.
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around the schools.
tools.v_buffer(
    input="schools",
    type="point",
    distance=500,
    output="bench_school_buffers",
)
