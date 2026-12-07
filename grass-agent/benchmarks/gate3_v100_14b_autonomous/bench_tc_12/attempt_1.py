from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to get its data type and other details
elevation_info = tools.describe_raster(map_name="elevation")

# Compute shaded relief from the elevation raster
tools.r_shade(
    elevation="elevation",
    shade="bench_relief",
    azimuth=315,
    altitude=45
)
