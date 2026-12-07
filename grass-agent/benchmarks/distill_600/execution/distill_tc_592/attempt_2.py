from grass.tools import Tools

import grass.script

tools = Tools()

# Use the extent and cell size of the elevation raster for the Voronoi output
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    # Voronoi/Thiessen polygons (areas) around the schools points
    # Note: no -a flag, input is points, output tessellation is areas
    tools.v_voronoi(
        input="schools",
        output="distill_schools_voronoi_areas",
        overwrite=True,
    )
