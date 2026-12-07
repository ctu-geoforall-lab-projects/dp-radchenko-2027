from grass.tools import Tools
tools = Tools()

# "roadsmajor" is the closest available roads vector in the dataset.
tools.v_clean(
    input="roadsmajor",
    output="bench_roads_clean",
    type="line",
    tool=["snap", "rmdupl"],
    threshold=[1, 0]
)
