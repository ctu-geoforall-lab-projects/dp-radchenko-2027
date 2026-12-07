from grass.tools import Tools

tools = Tools()

# Fill depressions in the elevation raster and derive the D8 drainage
# flow direction map (GRASS aspect format: degrees CCW from east).
# Intermediate depressionless elevation map: bench_filled_elevation
tools.r_fill_dir(
    input="elevation",
    output="bench_filled_elevation",
    direction="bench_flow_direction",
    format="grass",
    overwrite=True,
)
