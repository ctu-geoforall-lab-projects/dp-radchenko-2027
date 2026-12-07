from grass.tools import Tools
import grass.script

tools = Tools()

# Import boundary.shp as a vector layer named 'boundary'
tools.v_in_shp(map="boundary", input="boundary.shp")

# Set region to match the extent of the imported boundary vector so that subsequent operations are consistent
with grass.script.RegionManager():
    tools.g_region()

# Create a 50-meter buffer around the boundary vector
buffered_map = "boundary_buffer"
tools.v_buffer(input="boundary", output=buffered_map, width=50)
