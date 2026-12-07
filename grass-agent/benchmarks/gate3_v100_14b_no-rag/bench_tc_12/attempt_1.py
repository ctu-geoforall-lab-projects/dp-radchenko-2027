from grass.tools import Tools
tools = Tools()

tools.r_shaded_relief(input="elevation", output="bench_relief", azimuth=315, altitude=45)
