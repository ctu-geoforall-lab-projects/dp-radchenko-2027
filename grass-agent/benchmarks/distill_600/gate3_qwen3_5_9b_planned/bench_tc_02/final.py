from grass.tools import Tools
tools = Tools()
elevation = "elevation"
slope = "bench_slope"
aspect = "bench_aspect"
tools.r_slope_aspect(elevation=elevation, slope=slope, aspect=aspect)
