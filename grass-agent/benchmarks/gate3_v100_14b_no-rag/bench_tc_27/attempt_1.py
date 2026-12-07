from grass.tools import Tools
tools = Tools()

# Compute drainage direction
tools.r_watershed(elevation="elevation", drainage="drainage_dir")

# Delineate the subwatershed basin
tools.r_basins_elevation(elevation="elevation", drainage="drainage_dir", coor="640000,220000", basin="bench_basin")
