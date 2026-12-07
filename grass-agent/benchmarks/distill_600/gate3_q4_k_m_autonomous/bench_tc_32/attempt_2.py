from grass.tools import Tools

tools = Tools()

# Calculate slope from the elevation raster (degrees)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
)

# Reclassify slopes greater than 15 degrees into "steep" areas.
# r.recode is used instead of r.mapcalc because the input is a floating-point
# FCELL raster (elevation), which r.mapcalc cannot reclassify; r.recode can
# handle both CELL and FCELL/DCELL inputs.
tools.r_recode(
    input="bench_steep_slope",
    output="bench_steep_tmp",
    rules="-",
    rules_text="15:90:steep\n",
)

# Convert the "steep" areas raster to vector polygons (area features)
tools.r_to_vect(
    input="bench_steep_tmp",
    output="bench_steep",
    type="area",
)
