from grass.tools import Tools
tools = Tools()

# Convert the boundary_region vector to a raster with a 30-meter resolution
with grass.script.RegionManager():
    tools.g_region(res=30, flags="a")  # Set region resolution to 30 meters and align
    tools.v_to_rast(input="boundary_region", output="bench_region_raster", type="area", use="cat")
