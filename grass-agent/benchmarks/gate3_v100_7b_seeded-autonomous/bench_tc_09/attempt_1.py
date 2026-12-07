from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(expression="bench_elevation_double = elevation * 2", output="bench_elevation_double")
