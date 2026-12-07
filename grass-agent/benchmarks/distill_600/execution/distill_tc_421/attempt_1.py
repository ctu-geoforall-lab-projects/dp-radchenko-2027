from grass.tools import Tools
import grass.script

tools = Tools()

# Voronoi diagrams are limited by the current computational region,
# so temporarily match the extent/resolution of the elevation raster.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_voronoi(
        input="firestations",
        output="distill_firestations_voronoi_polys",
    )
