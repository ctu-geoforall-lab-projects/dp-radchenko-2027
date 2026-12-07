from grass.tools import Tools

tools = Tools()

# Set computational region to 30 m and align to the boundary_region vector map.
# r.region -a is used so that the boundaries are aligned to row/column edges of
# the next nearest cell, not the exact edges of the boundary_region polygons.
with grass.script.RegionManager():
    tools.g_region(res=30, flags="a")
    tools.v_to_rast(
        input="boundary_region",
        type="area",
        use="value",
        value=1,
        output="bench_region_raster",
    )
