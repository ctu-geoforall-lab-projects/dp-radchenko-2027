from grass.tools import Tools
tools = Tools()

tools.r_watershed(elevation="elevation", drainage="drainage_dir")
tools.r_water_outlet(input="drainage_dir", output="bench_basin", coordinates="640000,220000")
