from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lake_polygons", type="area")

# Create a 100-meter buffer around the lakes polygons
tools.v_buffer(input="lake_polygons", output="lake_buffer", distance=100, units="meters")

# Rasterize the buffered polygons
with grass.script.RegionManager():
    tools.g_region(east=216500, west=216400, north=635100, south=635000, resolution=100)
    tools.v_to_rast(input="lake_buffer", output="bench_lake_buffer_raster", use="cat")

# Save the buffered polygons as a vector map
tools.v_export(input="lake_buffer", output="bench_lake_buffer")
