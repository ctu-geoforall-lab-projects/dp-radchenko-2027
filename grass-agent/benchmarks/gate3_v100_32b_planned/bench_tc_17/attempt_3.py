from grass.tools import Tools
tools = Tools()
import grass.script

# Determine the resolution of the input elevation map
input_map = "elevation"
with grass.script.RegionManager():
    grass.script.run_command("g.region", raster=input_map, flags="p")
    region_info = grass.script.parse_command("g.region", flags="g")
    ew_res = float(region_info["ewres"])
    ns_res = float(region_info["nsres"])

# Smooth the elevation raster with a 5x5 moving average window
tools.r_resamp_rst(input=input_map, ew_res=ew_res, ns_res=ns_res, smooth="smooth_5x5", tension=10.0, output="bench_elevation_smoothed")
