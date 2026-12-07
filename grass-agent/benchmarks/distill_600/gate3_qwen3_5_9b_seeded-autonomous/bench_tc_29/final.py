from grass.tools import Tools
tools = Tools()

# Import schools shapefile into a vector map
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around schools and write to bench_school_buffers
tools.r_buffer(input="schools", output="bench_school_buffers", distances=500, units="meters")
