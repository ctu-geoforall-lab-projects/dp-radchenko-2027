from grass.tools import Tools
tools = Tools()

# Compute shaded relief from the elevation raster
tools.r_relief(input="elevation", output="elevation_shade", altitude=45, azimuth=315)
