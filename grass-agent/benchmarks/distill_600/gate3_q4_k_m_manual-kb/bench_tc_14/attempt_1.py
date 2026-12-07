from grass.tools import Tools

tools = Tools()

# Remove duplicate line segments (rmdupl) and snap nodes within 1 meter.
# The -c flag automatically removes duplicates after snapping, so only one
# tool is needed with a threshold of 1 m.
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    type="line",
    tool=["rmdupl", "snap"],
    threshold=[0, 1],
    flags="c",
)
