from grass.tools import Tools
import grass.script

tools = Tools()

# First, set the region to match the elevation map's extent
tools.g_region(map="elevation")

# Interpolate elevation surface from vector points using v.surf.rst
tools.v_surf_rst(
    input="elev_points",
    elevation="bench_interpolated_elevation",
    overwrite=True
)
