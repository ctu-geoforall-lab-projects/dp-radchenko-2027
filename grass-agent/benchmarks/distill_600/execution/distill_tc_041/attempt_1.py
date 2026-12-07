from grass.tools import Tools
tools = Tools()

tools.r_grow(
    input="lakes",
    output="distill_lakes_grown_3c",
    radius=3.01,
    metric="euclidean",
    overwrite=True,
)
