from grass.tools import Tools
tools = Tools()

# Ensure the computational region matches the extent and resolution of the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Interpolate a continuous elevation surface from the elev_points vector using a tension spline
tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation", tension=40.0)
