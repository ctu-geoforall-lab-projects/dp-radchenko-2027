from grass.tools import Tools
import os

tools = Tools()

# Define output map name
output_map = "bench_interpolated_elevation"

# Import temporary region manager for GRASS 8.5
region_manager_class = script.RegionManager

with region_manager_class():
    # Set the region to cover the area of interest (using boundary_region as a safe default extent)
    tools.g_region(map="boundary_region", res=10)

    # Interpolate elevation from points using tension spline
    # Using v.surf.idw is a common choice, but the request specifies "tension spline".
    # In GRASS GIS, v.surf.rst supports 'spline' with a tension parameter.
    # We will use v.surf.rst with method='spline' and tension=1.0 (or adjust as needed for standard spline behavior).
    # Note: The exact tension value might depend on the implementation details of v.surf.rst in GRASS 8.5.
    # We'll assume a reasonable tension value or default if not specified further.

    tools.v_surf_rst(
        input="elev_points",
        output=output_map,
        method="spline",
        tension=1.0,  # Tension parameter for spline interpolation
        n_threads=-1,
        overwrite=False
    )
