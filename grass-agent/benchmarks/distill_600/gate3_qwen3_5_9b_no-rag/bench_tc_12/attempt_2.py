from grass.tools import Tools
tools = Tools()
result = tools.r_slope_aspect(elevation="elevation", aspect=315, altitude=45, output="bench_relief")
