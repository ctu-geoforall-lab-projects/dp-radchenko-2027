from grass.tools import Tools

tools = Tools()

# Remove duplicate line segments from the road network
tools.v_clean(
    input="roadsmajor",
    layer="-1",
    type="line",
    output="bench_roads_clean_tmp",
    tool="rmdupl",
)

# Snap nodes of the cleaned road network with a 1-meter threshold
tools.v_clean(
    input="bench_roads_clean_tmp",
    layer="-1",
    type="point,line,boundary,centroid,area,face,kernel",
    output="bench_roads_clean",
    tool="snap",
    threshold=1,
)
