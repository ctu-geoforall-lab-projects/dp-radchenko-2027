from grass.tools import Tools
tools = Tools()

# Clean the road network by removing duplicate line segments and snapping nodes.
# v.clean flags d (dissolve) removes exact duplicates, while n (snap) fuses
# nearby node vertices up to the 1 m threshold (-t flag).
tools.v_clean(
    input="roads",
    output="bench_roads_clean",
    type="line",
    tool=["rmdupl", "snap"],
    threshold=1,
)
