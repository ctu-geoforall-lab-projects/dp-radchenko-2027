from grass.tools import Tools
tools = Tools()

drainage = "bench_drainage"
tools.r_watershed(elevation="elevation", drainage=drainage)
tools.r_water_outlet(input=drainage, output="bench_basin", coordinates="640000,220000")
