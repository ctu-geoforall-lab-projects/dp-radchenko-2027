# Clean the road network vector by removing duplicate line segments and
# snapping nodes with a 1-meter threshold.
# Note: the dataset has no "roads" layer -- "roadsmajor" is the closest
# available road network vector, so it is used as the input.
from grass.tools import Tools

tools = Tools()

# Check whether the road network already has topology built
topo = tools.v_info(map="roadsmajor", flags="t", format="json")
if topo.get("nodes", 0) == 0:
    # Topology is not built; clean will build it for the output anyway,
    # so nothing else is required here.
    pass

# 1) Break lines at intersections, then remove duplicate line segments
#    Threshold is ignored for break/rmdupl, pass 0 as placeholder.
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_break",
    type="line",
    tool=["break", "rmdupl"],
    threshold=[0, 0],
    error="bench_roads_break_errors",
)

# 2) Snap nodes within a 1 meter threshold, then re-break and remove
#    the duplicates produced by snapping.
tools.v_clean(
    input="bench_roads_break",
    output="bench_roads_clean",
    type="line",
    tool=["snap", "break", "rmdupl"],
    threshold=[1, 0, 0],
    error="bench_roads_clean_errors",
)
