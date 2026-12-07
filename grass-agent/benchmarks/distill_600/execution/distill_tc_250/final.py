from grass.tools import Tools

tools = Tools()

# Cumulative least-cost travel cost surface from all hospitals
# Direction raster is required later by r.drain -d
tools.r_cost(
    input="elevation",
    start_points="hospitals",
    output="distill_elev_cost_from_hosp",
    outdir="distill_hosp_cost_dir",
    flags="k",
    overwrite=True,
)

# Trace least-cost drain path from the specified coordinate
# back to the nearest hospital, producing both raster and vector outputs
tools.r_drain(
    input="distill_elev_cost_from_hosp",
    direction="distill_hosp_cost_dir",
    start_coordinates="638000,223000",
    output="distill_hosp_drain_rast",
    drain="distill_hosp_drain_line",
    flags="d",
    overwrite=True,
)
