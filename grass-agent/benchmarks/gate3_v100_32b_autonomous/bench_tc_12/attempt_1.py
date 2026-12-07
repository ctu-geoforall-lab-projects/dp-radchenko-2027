from grass.tools import Tools
tools = Tools()
tools.r_slope_aspect(elevation="elevation", aspect="aspect", slope="slope", zscale=1.0, scale=1.0, units="degrees")
tools.r_relief(input="elevation", output="bench_relief", altitude=45, azimuth=315, zscale=1.0)
