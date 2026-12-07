from grass.tools import Tools
import grass.script

tools = Tools()

# Work on the lakes raster's native grid, restoring the original region afterwards
with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    # Vectorize the non-NULL water bodies (NULL cells are skipped by r.to.vect)
    # into area (polygon) features; -s smooths the corners of the area edges
    tools.r_to_vect(
        input="lakes",
        output="distill_lakes_vector_polys",
        type="area",
        column="value",
        flags="s",
        overwrite=True,
    )
