from grass.tools import Tools
tools = Tools()
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    tool=["rmdupl", "snap"],
    threshold=[0, 1.0],
    type="line"
)
