from grass.tools import Tools

tools = Tools()

# Cumulative movement cost surface: elevation values used directly as per-cell cost
tools.r_cost(
    input="elevation",
    start_points="firestations",
    output="distill_fire_elev_cost_surf",
    outdir="distill_fire_elev_dir",
)

# Least-cost path from hospitals back to firestations
tools.r_path(
    input="distill_fire_elev_dir",
    start_points="hospitals",
    vector_path="distill_hosp_to_fire_lcp",
)
