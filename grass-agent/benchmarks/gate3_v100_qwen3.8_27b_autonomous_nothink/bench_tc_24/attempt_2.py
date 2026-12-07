from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(expression="bench_lakes_mask = if(lakes == 34300, 1, 0)")
