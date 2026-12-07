from grass.tools import Tools
tools = Tools()

tools.r_shaded_relief(elevation="elevation", azimuth=315, altitude=45, output="bench_relief")
