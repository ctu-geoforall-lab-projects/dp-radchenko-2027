from grass.tools import Tools
tools = Tools()

# Step 1: Calculate aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect", format="degrees", precision="FCELL", zscale=1.0, nprocs=0, memory=300)

# Step 2: Create raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 && aspect <= 360, 1, if(aspect >= 0 && aspect <= 45, 1, 0))")
