from grass.tools import Tools

tools = Tools()

# Import schools.shp into the current project/mapset (v.import fuses
# overlapping geometries by default; -o forces a simple copy instead)
tools.v_import(input="schools.shp", output="bench_school_buffers")

# Create 500 m buffers around the school points
tools.v_buffer(
    input="bench_school_buffers",
    type="point",
    distance=500,
    output="bench_school_buffers_500m",
)
