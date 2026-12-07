from grass.tools import Tools
tools = Tools()
tools.r_mapcalc(expression="bench_lakes_mask = if(i.isnull(baseline), null(), i.if(baseline > 0, 1, 0))")
tools.r_mask(raster="bench_lakes_mask", output="bench_lakes_mask")
