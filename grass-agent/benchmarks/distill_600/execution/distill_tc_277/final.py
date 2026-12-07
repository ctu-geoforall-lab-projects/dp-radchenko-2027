from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="geology")

    # Group contiguous cells of identical category, including diagonal neighbors
    tools.r_clump(
        input="geology",
        output="distill_geology_clumps_diag",
        flags="d",
        overwrite=True,
    )

    # Convert the raster clumps into vector area (polygon) features
    tools.r_to_vect(
        input="distill_geology_clumps_diag",
        output="distill_geology_clump_polys",
        type="area",
        column="value",
        flags="s",
        overwrite=True,
    )
