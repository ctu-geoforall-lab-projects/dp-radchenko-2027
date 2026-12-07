from grass.tools import Tools
tools = Tools()

# Import the schools vector map
tools.v_import(input="schools.shp", output="schools", overwrite=True)

# Create 500-meter buffers around the schools
tools.v_buffer(input="schools", output="bench_school_buffers", distance=500, overwrite=True)
