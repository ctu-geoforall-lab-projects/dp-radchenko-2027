from grass.tools import Tools
tools = Tools()

# Import the schools shapefile (assumed present as schools.shp in the working directory;
# the dataset also already provides a "schools" vector map)
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around schools and write to bench_school_buffers
tools.v_buffer(input="schools", output="bench_school_buffers", distance=500)
