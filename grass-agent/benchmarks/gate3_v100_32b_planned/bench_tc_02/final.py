from grass.tools import Tools
tools = Tools()
import grass.script

elevation_map = "elevation"
slope_output = "bench_slope"
aspect_output = "bench_aspect"

with grass.script.RegionManager():
    tools.g_region(raster=elevation_map)

tools.r_slope_aspect(elevation=elevation_map, slope=slope_output, aspect=aspect_output, format="degrees", precision="FCELL")
