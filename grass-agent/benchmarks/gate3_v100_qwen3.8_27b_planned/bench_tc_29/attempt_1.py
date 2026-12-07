from grass.tools import Tools
tools = Tools()

# Import schools shapefile
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around the schools
tools.v_buffer(input="schools", output="bench_school
