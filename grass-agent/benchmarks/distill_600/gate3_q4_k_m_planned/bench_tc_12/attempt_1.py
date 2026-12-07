from grass.tools import Tools

tools = Tools()

# Create shaded relief from the elevation raster with sun azimuth 315 and altitude 45.
# The default zscale=1 is used; no units override is needed as the elevation map is in meters.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    altitude=45,
    azimuth=315,
)
