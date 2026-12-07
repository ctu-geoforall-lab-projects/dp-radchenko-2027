from grass.tools import Tools
tools = Tools()

tools.r_watershed(
    elevation="elevation",
    accumulation="distill_flow_accum_2k",
    basin="distill_subbasins_2k_rast",
    threshold=2000,
)

tools.r_to_vect(
    input="distill_subbasins_2k_rast",
    output="distill_subbasins_2k_polys",
    type="area",
)
