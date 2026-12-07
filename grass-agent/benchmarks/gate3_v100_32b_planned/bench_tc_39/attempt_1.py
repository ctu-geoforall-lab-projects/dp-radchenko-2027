from grass.tools import Tools
tools = Tools()
import grass.script

# Convert lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_polygon", type="area", flags="s")

# Create a 100-meter buffer around the lakes polygons
tools.v_buffer(input="lakes_polygon", output="bench_lake_buffer", distance=100, units="meters")

# Rasterize the buffered polygons
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.v_to_rast(input="bench_lake_buffer", type="area", output="bench_lake_buffer_raster", use="value", value=1)
