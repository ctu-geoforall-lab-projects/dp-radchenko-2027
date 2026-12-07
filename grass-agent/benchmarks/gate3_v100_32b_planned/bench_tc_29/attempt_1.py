from grass.tools import Tools
tools = Tools()

# Import schools shapefile
tools.v_import(input="schools.shp", output="schools_imported")

# Create 500-meter buffers around the schools
tools.v_buffer(input="schools_imported", output="bench_school_buffers", distances=500, units="meters")
