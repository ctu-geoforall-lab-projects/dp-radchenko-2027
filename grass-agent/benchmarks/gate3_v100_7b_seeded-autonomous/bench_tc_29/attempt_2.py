from grass.tools import Tools
tools = Tools()

# Import schools.shp
tools.v_import(input="schools.shp", output="schools_imported")

# Buffer schools at 500 meters
with grass.script.RegionManager():
    tools.g_region(extent="schools_imported")
    tools.r_buffer(input="schools_imported", output="school_buffers", distances=500, units="meters")

# Create a new vector layer to store the buffered areas
tools.v_export(input="school_buffers", output="bench_school_buffers")
