from grass.tools import Tools

tools = Tools()

# Import schools.shp into the current project (mapset)
tools.v_import(input="schools.shp", output="schools")

# Create 500 m buffers around the school points.
# v.buffer fuses overlapping buffer zones by default,
# so the result is a single fused buffer raster map.
tools.v_buffer(
    input="schools",
    type="point",
    distance=500,
    output="bench_school_buffers",
)
