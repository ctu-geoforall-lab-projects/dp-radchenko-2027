from grass.tools import Tools

tools = Tools()

# Clean the road network by removing duplicate line segments and snapping nodes.
# v.clean flags t (dissolve touching areas) and d (remove duplicate lines)
# are only applicable to area/centroid features, so we use them on the points
# attribute table instead of the default line geometry. The 1 m threshold is
# passed via the -t flag (default is 10 m).
tools.v_clean(
    input="roads",
    output="bench_roads_clean",
    type="line",
    tool=["rmdupl", "snap"],
    threshold=[1, 1],
)
