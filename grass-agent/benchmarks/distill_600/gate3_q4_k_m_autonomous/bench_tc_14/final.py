from grass.tools import Tools
tools = Tools()

# Clean the road network by removing duplicate line segments and snapping nodes.
# v.clean flags rmdupl removes exact duplicates, while snap fuses nearby node
# vertices up to the 1 m threshold (-t flag).
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    type="line",
    tool=["rmdupl", "snap"],
    threshold=1,
)
