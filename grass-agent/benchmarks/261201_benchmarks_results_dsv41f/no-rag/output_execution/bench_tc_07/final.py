from grass.tools import Tools
tools = Tools()

import grass.script

# Import boundary.shp
tools.v_in_ogr(input="boundary.shp", output="boundary")

# Create a 50-meter buffer around the imported boundary
tools.v_buffer(input="boundary", output="bench_boundary_buffer", distance=50)

# Attach an attribute table (with a category column) so raster statistics can be stored
tools.v_db_addtable(map="bench_boundary_buffer", columns="cat integer")

# Compute mean elevation for each buffered polygon within a temporary region
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="bench_boundary_buffer",
        raster="elevation",
        method="average",
        column_prefix="elev_",
    )
