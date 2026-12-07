from grass.tools import Tools
tools = Tools()

# Set computational region based on the extent of the input vector map elev_points
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="elev_points", flags="p")

# Interpolate elevation surface from point data using v.surf.rst
tools.v_surf_rst(
    input="elev_points",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    flags=""
)
