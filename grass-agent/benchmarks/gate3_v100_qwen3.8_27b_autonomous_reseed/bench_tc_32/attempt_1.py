from grass.tools import Tools
tools = Tools()

# Step 1: Calculate slope (in degrees) from elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_steep_slope",
    format="degrees",
    precision="FCELL"
)

# Step 2: Reclassify — keep only cells with slope > 15 degrees as steep (value 1),
#         set all others to NULL so only steep areas are polygonized.
#         (Using r.mapcalc because the slope raster is FCELL; r.reclass requires CELL.)
tools.r_mapcalc(
    expression="steep_areas = if(bench_steep_slope > 15.0, 1, null())"
)

# Step 3: Convert the steep-areas raster to vector polygons
tools.r_to_vect(
    input="steep_areas",
    output="bench_steep",
    type="area"
)
