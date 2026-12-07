from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to area polygons (CELL values; -v flag)
tools.r_to_vect(input="lakes", output="bench_lake_polygons", type="area", flags="v")

# Create a 100-meter buffer around the lake polygons
tools.r_buffer(input="bench_lake_polygons", output="bench_lake_buffer_raster", distances=100, units="meters")
