from grass.tools import Tools
tools = Tools()

tools.r_buffer(
    input="lakes",
    output="distill_lakes_rast_buf250m",
    distances=250,
    units="meters",
    overwrite=True,
)
