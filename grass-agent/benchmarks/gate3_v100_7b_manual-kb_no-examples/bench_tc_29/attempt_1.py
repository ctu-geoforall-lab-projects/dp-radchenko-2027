from grass.tools import Tools
tools = Tools()

# Import the schools.shp vector file
tools.v_import(input="schools.shp", output="schools")

# Create 500-meter buffers around the schools
tools.v_buffer(input="schools", output="school_buffers", distances=500, units="meters")
