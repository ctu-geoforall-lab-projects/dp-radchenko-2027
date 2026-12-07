from grass.tools import Tools
tools = Tools()

# Set computational region to match the extent and resolution of the input vector map
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="elev_points")

# Perform spatial approximation using v.surf.rst
tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation", tension=40.0, zcolumn="z", overwrite=True)
