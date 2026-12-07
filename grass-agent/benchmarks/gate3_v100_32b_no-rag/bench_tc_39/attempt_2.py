from grass.tools import Tools
tools = Tools()
import grass.script

# Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_polygons", type="area")

# Create a 100-meter buffer around the lakes polygons
tools.v_buffer(input="lakes_polygons", output="lakes_buffer", distance=100)

# Rasterize the buffer
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.v_to_rast(input="lakes_buffer", output="bench_lake_buffer_raster", use="value", type="area", value=1)

# Rename the buffered polygons vector map
tools.g_rename(vector="lakes_buffer,bench_lake_buffer")
