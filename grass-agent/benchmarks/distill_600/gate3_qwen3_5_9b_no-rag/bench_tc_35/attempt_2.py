from grass.tools import Tools
import os
import grass.script

tools = Tools()

# Define output map name
output_map = "bench_interpolated_elevation"

# Import temporary region manager for GRASS 8.5
region_manager_class = grass.script.RegionManager

with region_manager_class():
    # Set the region to cover the area of interest (using boundary_region as a safe default extent)
    tools.g_region(region="boundary_region", res=10, overwrite=True)

    # Interpolate elevation from points using tension spline
    # Using v.surf.rst supports 'spline' with a tension parameter.
    # We will use v.surf.rst with method='spline' and tension=1.0.
    tools.v_surf_rst(
        input="elev_points",
        output=output_map,
        method="spline",
        tension=1.0,
        n_threads=-1,
        overwrite=True
    )
