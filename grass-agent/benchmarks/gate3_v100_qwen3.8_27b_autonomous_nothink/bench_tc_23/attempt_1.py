from grass.tools import Tools
tools = Tools()

# r.fill.dir computes both a depressionless elevation map and a flow direction map.
# We use the input 'elevation' and write the direction map to 'bench_flow_direction'.
# We must also specify an output for the filled elevation map (required parameter).
tools.r_fill_dir(
    input="elevation",
    output="elevation_filled",
    direction="bench_flow_direction"
)
