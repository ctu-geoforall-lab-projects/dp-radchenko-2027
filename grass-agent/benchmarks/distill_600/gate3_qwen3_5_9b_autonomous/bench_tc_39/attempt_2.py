from grass.tools import Tools
import grass.script as gs
tools = Tools()

with gs.RegionManager():
    tools.g_region(raster="lakes")

# Convert lakes raster to polygons
tools.r_to_vect(input="lakes", output="bench_lake_polygons", type="area", overwrite=True)

# Create 100-meter buffer around the lake polygons
tools.v_buffer(input="bench_lake_polygons", distance=100, output="bench_lake_buffer", overwrite=True)

# Rasterize the buffered polygons. Note: flags={"-a": True} in previous attempt caused schema mismatch (v.to.rast does not accept 'flags' as a dict).
# Using type="area" to rasterize areas; the buffer is a polygon vector so this works.
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", overwrite=True)
