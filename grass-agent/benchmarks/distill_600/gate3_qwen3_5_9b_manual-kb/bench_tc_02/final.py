from grass.tools import Tools
tools = Tools()
slope_map = "bench_slope"
aspect_map = "bench_aspect"
elevation_map = "elevation"
tools.r_slope_aspect(elevation=elevation_map, slope=slope_map, aspect=aspect_map, format="degrees")
