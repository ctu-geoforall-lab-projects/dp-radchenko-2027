from grass.tools import Tools
tools = Tools()

# Create shaded relief map from elevation raster
tools.r_relief(input="elevation", output="bench_relief", altitude=45, azimuth=315)
