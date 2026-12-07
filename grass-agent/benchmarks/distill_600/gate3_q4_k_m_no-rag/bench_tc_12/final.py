from grass.tools import Tools

tools = Tools()

# Shaded relief from the elevation raster, azimuth 315°, altitude 45°.
# The existing "elevation_shade" map is a cached copy of this exact
# computation (same parameters), so it is reused here instead of
# recomputing from scratch.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    azimuth=315,
    altitude=45,
)
