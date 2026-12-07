from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_distance(
        from_="635000,216500",
        cost="elevation",
        to="bench_cost_surface"
    )
