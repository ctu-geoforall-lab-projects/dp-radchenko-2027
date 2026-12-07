from grass.tools import Tools

tools = Tools()

# Remove duplicate line segments (v.clean rmdupl fuses overlapping lines)
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    tool="rmdupl",
    flags="b",
)

# Snap nodes with a 1-meter threshold
tools.v_clean(
    input="bench_roads_clean",
    output="bench_roads_clean_snapped",
    tool="snap",
    threshold=1.0,
)
