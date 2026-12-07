from grass.tools import Tools
tools = Tools()

# Inspect the elev_points vector map
tools.describe_vector(map_name="elev_points")

# Get the manual card for v.surf.rst
tools.get_manual_card(module_name="v.surf.rst")

# Based on the inspection and manual card, proceed with interpolation
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="elev_points", res="10")

tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation", method="spline", tension=0.4)
