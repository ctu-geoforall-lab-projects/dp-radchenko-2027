from grass.tools import Tools
tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="bench_elevation_smoothed",
    method="average",
    size=5,
)
