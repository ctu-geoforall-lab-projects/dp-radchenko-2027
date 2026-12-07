from grass.tools import Tools
import grass.script

with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(raster="elevation")

slope_output = "tmp_slope"
aspect_output = "tmp_aspect"

tools.r_slope_aspect(elevation="elevation", slope=slope_output, aspect=aspect_output)

north_facing_expr = "(aspect > 315) + (aspect < 45)"
bench_north_facing = "bench_north_facing"

tools.r_mapcalc(expression=f"{bench_north_facing} = ({north_facing_expr})")
