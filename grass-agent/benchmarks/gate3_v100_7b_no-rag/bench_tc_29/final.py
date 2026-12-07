from grass.tools import Tools
tools = Tools()

# Import the schools.shp vector
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around the schools
tools.v_buffer(input="schools", output="schools_buffers", distance="500")

# Rename the buffers to bench_school_buffers
tools.g_rename(type="vector", old="schools_buffers", new="bench_school_buffers")
