from grass.tools import Tools
tools = Tools()
import grass.script

# Set region to lakes' native grid (nsres=ewres=10) so 3 cells = 30 map units
with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    # Binary mask: 1 where lakes (non-null), NULL elsewhere
    tools.r_mapcalc(expression="distill_lakes_binary = if(!isnull(lakes), 1, null())")

    # Grow outward 3 cells using Euclidean distance:
    # 3 cells * 10 m/row-res = 30 map units; value=1 propagates into all
    # cells within 30 Euclidean units, cells beyond remain NULL.
    tools.r_grow_distance(
        input="distill_lakes_binary",
        value="distill_lakes_grown_3cells",
        metric="euclidean",
        maximum_distance=30,
    )

    # Clean up temp binary mask
    tools.g_remove(type="raster", name="distill_lakes_binary", flags="f")
