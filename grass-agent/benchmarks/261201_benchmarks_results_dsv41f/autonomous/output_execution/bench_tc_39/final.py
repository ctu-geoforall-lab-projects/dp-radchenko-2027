from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to vector areas (lakes raster is CELL; each
# contiguous lake gets a unique category when the -v flag is not used).
tools.r_to_vect(
    input="lakes",
    output="bench_lakes_poly",
    type="area",
    flags="s",
    overwrite=True,
)

# Create a 100-meter buffer around the lake polygons
tools.v_buffer(
    input="bench_lakes_poly",
    output="bench_lake_buffer",
    type="area",
    distance=100,
    overwrite=True,
)

# Rasterize the buffered polygons (value 1 in all buffer areas)
tools.v_to_rast(
    input="bench_lake_buffer",
    output="bench_lake_buffer_raster",
    type="area",
    use="value",
    value=1,
    overwrite=True,
)
