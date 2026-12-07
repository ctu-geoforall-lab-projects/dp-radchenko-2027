from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments and snapping nodes with a 1-meter threshold
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    tool=["snap", "rmdupl"],
    type="line",
    threshold=[1.0, 0.0]
)
