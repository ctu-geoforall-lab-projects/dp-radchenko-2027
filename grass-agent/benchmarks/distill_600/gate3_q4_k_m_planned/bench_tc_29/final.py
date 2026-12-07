from grass.tools import Tools

tools = Tools()

# Import schools.shp into the current project (project CRS is UTM, so no reprojection needed)
tools.v_import(input="schools.shp", output="bench_school_buffers")

# Create 500 m buffers around the school points
tools.v_buffer(
    input="bench_school_buffers",
    output="bench_school_buffers_500m",
    type="point",
    distance=500,
)
