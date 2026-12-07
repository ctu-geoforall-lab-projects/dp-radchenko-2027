from grass.tools import Tools
tools = Tools()

# Import schools.shp shapefile
tools.v_in_ogr(input="schools.shp", output="schools_import", type="point")

# Create 500-meter buffers around the imported schools
tools.v_buffer(input="schools_import", output="bench_school_buffers", distance=500)
