from grass.tools import Tools

tools = Tools()

# boundary_region is a single polygon (area) feature in the region map.
# v.to.rast type=area with use="cat" transfers the single area's category
# value (1) into raster cells, producing a 30 m coverage of that single
# polygon across the entire current computational region.
tools.v_to_rast(
    input="boundary_region",
    output="bench_region_raster",
    type="area",
    use="cat",
)
