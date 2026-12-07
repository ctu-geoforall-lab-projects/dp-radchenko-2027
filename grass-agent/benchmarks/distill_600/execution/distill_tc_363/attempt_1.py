from grass.tools import Tools

tools = Tools()

# Extract polygon boundaries (boundary primitives) from zipcodes into a line map
tools.v_extract(
    input="zipcodes",
    layer="-1",
    type="boundary",
    output="distill_zipcodes_bndry_lines",
)

# Create a 50 m buffer around the boundary lines; v.buffer fuses (dissolves)
# overlapping buffers by default, yielding a single dissolved buffer map
tools.v_buffer(
    input="distill_zipcodes_bndry_lines",
    output="distill_zipcodes_bndry_buf50m",
    type="line",
    distance=50,
)
