from grass.tools import Tools
tools = Tools()

# Compute shaded relief from the elevation raster with sun azimuth 315 and sun altitude 45
tools.r_relief(input="elevation", output="bench_relief", altitude=45, azimuth=315)
