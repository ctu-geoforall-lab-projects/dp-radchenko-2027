from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments and snapping nodes with a 1-meter threshold
cleaned_roads = tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    type="line",
    tool=["rmdupl", "snap"],
    threshold=[0, 1],
    flags="c"
)
