from grass.tools import Tools
tools = Tools()
tools.r_neighbors(input="elevation", output="bench_elevation_smoothed", window="5x5", method="average")
