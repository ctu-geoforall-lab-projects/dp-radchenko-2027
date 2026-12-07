from grass.tools import Tools
tools = Tools()
import grass.script

# Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_polygons", type="area")

# Create a 100-meter buffer around the polygons
tools.v_buffer(input="lakes_polygons", output="bench_lake_buffer", distances=100, units="meters")

# Rasterize the buffered polygons
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", use="value", value=1)
