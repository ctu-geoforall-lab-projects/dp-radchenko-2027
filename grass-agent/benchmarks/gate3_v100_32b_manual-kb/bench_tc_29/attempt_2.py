from grass.tools import Tools
tools = Tools()
import grass.script

# Import schools.shp
tools.v_import(input="schools.shp", output="schools", flags="o")

# Convert vector schools to raster
with grass.script.RegionManager():
    tools.g_region(vector="schools", res=10)
    tools.v_to_rast(input="schools", output="schools_raster", use="attr", attribute_column="cat")

# Create 500-meter buffers around the schools
with grass.script.RegionManager():
    tools.g_region(raster="schools_raster")
    tools.r_buffer(input="schools_raster", output="bench_school_buffers", distances=500, units="meters")
