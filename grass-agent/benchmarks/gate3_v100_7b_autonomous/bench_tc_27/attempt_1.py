from grass.tools import Tools
tools = Tools()

# Inspect raster layers
tools.describe_raster(map_name="elevation")

# Compute drainage direction
tools.r_slope_aspect(elevation="elevation", aspect="aspect", slope="slope")

# Delineate subwatershed basin
tools.v_to_rast(input="streams", output="stream_rast", use="val", type="line")

tools.r_watershed(slope="slope", aspect="aspect", d8flow="d8flow", stream="stream_rast", basin="basin", init="640000,220000")

# Rename the basin raster to bench_basin
tools.g_rename(type="raster", old="basin", new="bench_basin")
