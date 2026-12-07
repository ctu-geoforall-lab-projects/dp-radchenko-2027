from grass.tools import Tools
tools = Tools()

# Create a temporary mask raster using r.mask
with grass.script.RegionManager():
    tools.r_mask(raster="lakes", flags="r")

# Convert the temporary mask raster to the desired output format
tools.r_mapcalc(expression="bench_lakes_mask = if(MASK, 1, 0)")
tools.r_null(map="bench_lakes_mask", null=0)
tools.r_null(map="bench_lakes_mask", setnull=1)
