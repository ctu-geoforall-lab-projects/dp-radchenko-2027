from grass.tools import Tools
tools = Tools()
tools.r_neighborhood(input="elevation", output="bench_elevation_smoothed", size=5, method="average")
