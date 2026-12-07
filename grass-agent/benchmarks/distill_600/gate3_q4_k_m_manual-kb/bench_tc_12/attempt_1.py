from grass.tools import Tools

tools = Tools()

# Create a shaded relief map using the elevation raster, azimuth 315 degrees,
# and altitude 45 degrees. The default zscale=1 is used.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    azimuth=315,
    altitude=45,
)
