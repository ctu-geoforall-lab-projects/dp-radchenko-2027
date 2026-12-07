from grass.tools import Tools
import grass.script

tools = Tools()

# Work on the native grid/extent of the elevation raster (10 m), then restore
# the user's original computational region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Rasterize railroad lines onto the elevation grid using raster value 1
    tools.v_to_rast(
        input="railroads",
        type="line",
        use="value",
        value=1,
        output="distill_railroads_rast_10m",
    )

    # Euclidean distance (in map units = meters for this projected CRS)
    # from every cell to the nearest railroad cell.
    tools.r_grow_distance(
        input="distill_railroads_rast_10m",
        distance="distill_railroads_euclid_dist",
        metric="euclidean",
    )
