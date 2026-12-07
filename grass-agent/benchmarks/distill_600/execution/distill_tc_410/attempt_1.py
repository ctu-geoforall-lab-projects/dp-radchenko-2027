from grass.tools import Tools
tools = Tools()

# Slope in degrees from the elevation raster on its native grid
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_for_cost_walk",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# Positive cost surface: slope + 1.0
tools.r_mapcalc(
    expression="distill_cost_surface_plus1 = distill_slope_for_cost_walk + 1.0",
    overwrite=True,
)

# Cumulative cost from hospitals points across the cost surface
tools.r_cost(
    input="distill_cost_surface_plus1",
    output="distill_hospitals_cum_cost",
    start_points="hospitals",
    overwrite=True,
)
