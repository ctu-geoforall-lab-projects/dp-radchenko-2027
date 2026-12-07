from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure the computational region matches elevation's native grid
# (1350 x 1500, 10 m resolution) so that every cell center is sampled.
# RegionManager restores the original region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Create one vector point per (non-NULL) cell center across the native grid.
    # npoints="100%" targets every cell; the -z flag stores the elevation
    # raster value as the Z coordinate, producing a 3D point map.
    # r.random requires a seed (or the -s flag), so provide seed=0.
    tools.r_random(
        input="elevation",
        npoints="100%",
        vector="distill_elev_cell_pts3d",
        seed=0,
        flags="z",
        overwrite=True,
    )
