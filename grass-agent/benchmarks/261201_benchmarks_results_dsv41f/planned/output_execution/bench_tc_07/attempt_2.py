from grass.tools import Tools
tools = Tools()

import grass.script

# Import the shapefile
tools.v_import(input="boundary.shp", output="boundary_import")

# Create 50 m buffer
tools.v_buffer(input="boundary_import", output="bench_boundary_buffer", distance=50)

# v.buffer output has no attribute table yet -> create one
tools.v_db_addtable(map="bench_boundary_buffer")

# Align the computational region to the DEM, then compute stats per polygon
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="bench_boundary_buffer",
        raster="elevation",
        column_prefix="elev",
        method="average",
    )
