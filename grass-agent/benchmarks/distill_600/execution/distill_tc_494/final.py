from grass.tools import Tools
tools = Tools()

import grass.script

# Work on the native grid of the elevation raster (no resampling).
# RegionManager restores the user's original computational region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # First pass: fill single-cell pits and resolve the majority of local
    # surface depressions, producing an intermediate depressionless surface
    # and D8 flow direction (grass angle format, same as r.slope.aspect).
    tools.r_fill_dir(
        input="elevation",
        output="tmp_fill_pass1",
        direction="tmp_fill_dir_pass1",
        format="grass",
    )

    # Second pass: re-run on the partially filled surface so that remaining
    # (locally nested) depressions are also resolved. The -f flag is NOT used
    # because we want the depressions actually filled, not only reported.
    tools.r_fill_dir(
        input="tmp_fill_pass1",
        output="distill_elev_depressionless",
        direction="distill_elev_fill_flowdir",
        format="grass",
    )

# Remove intermediate maps
tools.g_remove(
    type="raster",
    name="tmp_fill_pass1,tmp_fill_dir_pass1",
)
