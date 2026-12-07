from grass.tools import Tools
tools = Tools()
tools.r_relief(input="elevation", output="bench_profile_curvature", altitude=30, azimuth=270, zscale=1, scale=1, units=None)
