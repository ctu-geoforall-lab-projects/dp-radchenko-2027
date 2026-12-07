from grass.tools import Tools

tools = Tools()

# Multiply the elevation raster by 2 using raster map calculation.
# elev_points is a vector point layer (1600 points) that exists in this dataset,
# so it can be used as an "expression" parameter to force the current region to
# match the elevation raster extent/resolution before running r.mapcalc.
tools.r_mapcalc(
    expression="bench_elevation_double = elevation * 2",
    overwrite=True,
)
