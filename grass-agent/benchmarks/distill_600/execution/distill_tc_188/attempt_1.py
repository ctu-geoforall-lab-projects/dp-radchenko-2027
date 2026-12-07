from grass.tools import Tools

tools = Tools()

# Rescale elevation linearly to the range 1-255 (full input range is used)
tools.r_rescale(
    input="elevation",
    output="distill_elev_rescaled_1_to_255",
    to="1,255",
    title="Elevation rescaled to 1-255",
)
