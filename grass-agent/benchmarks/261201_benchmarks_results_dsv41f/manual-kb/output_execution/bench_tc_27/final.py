from grass.tools import Tools

tools = Tools()
tools.r_watershed(elevation="elevation", drainage="drainage_dir", overwrite=True)
tools.r_water_outlet(input="drainage_dir", output="bench_basin", coordinates="640000,220000", overwrite=True)
