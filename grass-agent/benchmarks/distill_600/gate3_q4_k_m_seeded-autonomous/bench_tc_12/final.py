from grass.tools import Tools

tools = Tools()

# Compute shaded relief from the elevation raster with sun azimuth 315 and
# sun altitude 45. The current region is already aligned to the elevation
# raster (10 m x 10 m), so no g.region change is needed.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    azimuth=315,
    altitude=45,
)
