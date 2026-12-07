from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(expression="bench_lakes_mask = if(lakes != null(), 1, 0)")
