from grass.tools import Tools

tools = Tools()

# Remove duplicate line segments (dissolve fuses overlapping segments)
tools.v_dissolve(
    input="roadsmajor",
    output="bench_roads_tmp",
)

# Snap nodes with a 1-meter threshold
tools.v_patch(
    input=["bench_roads_tmp"],
    output="bench_roads_clean",
    flags="s",
    snap_distance=1,
)
