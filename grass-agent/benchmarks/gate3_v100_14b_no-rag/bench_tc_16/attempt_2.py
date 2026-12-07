from grass.tools import Tools
tools = Tools()

import grass.script

# Set the computational region to match the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Create a start point vector
tools.v_create_input(**{
    "type": "point",
    "coordinates": "635000,216500",
    "output": "start_point"
})

# Compute the least-cost path
tools.r_cost(**{
    "input": "elevation",
    "output": "bench_cost_surface",
    "start_points": "start_point"
})
