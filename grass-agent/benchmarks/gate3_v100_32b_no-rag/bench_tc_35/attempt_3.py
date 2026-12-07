from grass.tools import Tools
tools = Tools()

import grass.script

# Set the computational region to match the extent and resolution of the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    # Perform tension spline interpolation
    tools.v_spline_interpolant(input="elev_points", output="bench_interpolated_elevation", method="tension", tension=0.3)
