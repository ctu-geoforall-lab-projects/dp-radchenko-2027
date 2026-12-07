from grass.tools import Tools
tools = Tools()

# Import the schools shapefile
tools.v_import(input="schools.shp", output="schools")

# Create a 500-meter buffer around the schools
tools.r_buffer(input="schools", output="bench_school_buffers", distances=500, units="meters")
