from grass.tools import Tools

tools = Tools()

tools.r_watershed(
    elevation="elevation",
    basin="distill_elev_basins_3k_rast",
    threshold=3000,
)

tools.r_to_vect(
    input="distill_elev_basins_3k_rast",
    output="distill_elev_basins_3k_polys",
    type="area",
)
