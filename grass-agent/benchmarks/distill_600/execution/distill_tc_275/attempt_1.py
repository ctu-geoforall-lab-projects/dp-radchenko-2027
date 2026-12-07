from grass.tools import Tools
tools = Tools()

# Slope in degrees from the elevation raster (FCELL), used as the cost surface
tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_cost_surface",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# Cumulative cost surface from firestations across the slope raster,
# also producing the movement direction raster needed by r.path
tools.r_cost(
    input="distill_slope_cost_surface",
    output="distill_fire_slope_cumcost",
    outdir="distill_fire_slope_dirs",
    start_points="firestations",
    overwrite=True,
)

# Least-cost vector path from hospitals back to the firestations
tools.r_path(
    input="distill_fire_slope_dirs",
    start_points="hospitals",
    vector_path="distill_hosp_to_fire_path",
    format="auto",
    overwrite=True,
)
