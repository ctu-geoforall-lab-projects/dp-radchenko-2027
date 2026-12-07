from grass.tools import Tools
import grass.script

tools = Tools()

# Match the grid extent and cell size of the elevation raster.
# Use a temporary region so the user's original region is restored afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Rasterize the streams vector lines with a constant value of 1
    tools.v_to_rast(
        input="streams",
        type="line",
        use="value",
        value=1,
        output="distill_streams_rast_10m",
        overwrite=True,
    )

    # Euclidean distance (in meters, map units are meters at 10 m resolution)
    # from every cell to the nearest stream cell
    tools.r_grow_distance(
        input="distill_streams_rast_10m",
        distance="distill_streams_euclid_dist",
        metric="euclidean",
        overwrite=True,
    )
