from grass.tools import Tools
tools = Tools()

# Create a 75 m buffer around the stream lines, keeping buffers undissolved
# (-t transfers categories so overlapping buffers are cut up rather than fused)
tools.v_buffer(
    input="streams",
    output="distill_streams_undissolved_75m",
    type="line",
    distance=75,
    flags="t",
)

# Dissolve all buffer polygons into a single unified riparian zone map.
# v.extract -d dissolves common boundaries based on output categories,
# so assigning new=0 to every area merges all of them into one entity.
tools.v_extract(
    input="distill_streams_undissolved_75m",
    output="distill_streams_dissolved_75m",
    type="area",
    new=0,
    flags="d",
)
