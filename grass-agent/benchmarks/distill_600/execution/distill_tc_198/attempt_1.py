from grass.tools import Tools
import grass.script

tools = Tools()

# Use the soils raster grid (extent + 10 m resolution) temporarily; the
# original computational region is restored on exit.
with grass.script.RegionManager():
    tools.g_region(raster="soils")

    # Rasterize streams lines with constant value 1 -> mask of stream cells
    tools.v_to_rast(
        input="streams",
        type="line",
        use="value",
        value=1,
        output="distill_streams_on_soils_mask",
    )

    # Euclidean distance (in meters) to nearest rasterized stream cell
    tools.r_grow_distance(
        input="distill_streams_on_soils_mask",
        distance="distill_streams_dist_on_soils",
        metric="euclidean",
        flags="m",
    )
