from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    bench_cost_surface = tools.r_cost(
        input="elevation",
        output="bench_cost_surface",
        start_coordinates="635000,216500"
    )
    bench_cost_surface
