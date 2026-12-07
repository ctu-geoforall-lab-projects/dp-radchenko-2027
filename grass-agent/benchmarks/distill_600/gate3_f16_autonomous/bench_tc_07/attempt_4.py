from grass.tools import Tools

tools = Tools()

# Import boundary.shp into a new vector map in the active dataset.
# boundary.shp is available as a shapefile on the search path.
tools.v_import(input="boundary.shp", output="bench_boundary")

# Create a 50 m buffer around the imported boundary polygons.
tools.v_buffer(
    input="bench_boundary",
    type="area",
    distance=50,
    output="bench_boundary_buffer",
)

# Mean elevation per buffered polygon: v.overlay with "and" operator
# keeps only those buffer polygons that actually intersect the elevation raster.
# r.stats.zonal requires both inputs to have the same number of map units,
# so the buffer polygons are projected into the elevation's computational region.
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_overlay(
        ainput="bench_boundary_buffer",
        atype="area",
        binput="elevation",
        blayer="1",  # Corrected: v.overlay requires a layer number for the raster
        operator="and",
        output="bench_boundary_buffer_clip",
    )

# Zonal statistics: mean elevation per buffered polygon.
tools.r_stats_zonal(
    base="bench_boundary_buffer_clip",
    cover="elevation",
    method="average",
    output="bench_boundary_buffer_stats",
)
