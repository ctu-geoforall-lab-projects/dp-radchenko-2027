from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    slope="distill_slope_deg_for_friction",
    format="degrees",
)

tools.r_mapcalc(
    expression="distill_slope_friction_cost = 1.0 + distill_slope_deg_for_friction / 10.0"
)

tools.r_cost(
    input="distill_slope_friction_cost",
    output="distill_hospitals_cost_surface",
    start_points="hospitals",
)
