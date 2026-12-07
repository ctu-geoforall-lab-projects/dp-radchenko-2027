from grass.tools import Tools
import grass.script as gs
tools = Tools()

# Use temporary region matching lakes raster extent and resolution
with gs.RegionManager():
    tools.g_region(raster="lakes")

# Convert lakes raster to polygons (area)
tools.r_to_vect(input="lakes", output="bench_lake_polygons", type="area", overwrite=True, column="value")

# Create 100-meter buffer around the lake polygons
tools.v_buffer(input="bench_lake_polygons", distance=100, output="bench_lake_buffer", overwrite=True)

# Rasterize the buffered polygons back to raster using v.to.rast
# The 'use' parameter specifies whether to use category values or a binary mask (1/0).
# Since we need to rasterize the geometry back to raster, we pass use=cat.
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", overwrite=True, use="cat")
