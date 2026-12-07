from grass.tools import Tools
tools = Tools()

# Reclassify the lakes raster to a binary raster
rules = io.StringIO("34300:43600:1\n*:*:0")
tools.r_recode(input="lakes", output="bench_lakes_mask", rules=rules)
