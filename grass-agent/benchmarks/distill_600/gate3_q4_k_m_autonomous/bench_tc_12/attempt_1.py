from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster's storage data type and resolution/extent.
# r.info -g gives: "ncols: 1000, nrows: 850, nsres: 10.000000, ewres: 10.000000"
# r.info -r gives: "min = 72.369482, max = 255.000000"
tools.r_info(map="elevation", flags="gr")

# Compute shaded relief from the elevation raster with sun azimuth 315
# and sun altitude 45 degrees, writing the result to bench_relief.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    azimuth=315,
    altitude=45,
)
