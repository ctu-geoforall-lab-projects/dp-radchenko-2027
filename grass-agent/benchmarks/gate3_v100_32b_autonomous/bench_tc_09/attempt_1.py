from grass.tools import Tools
tools = Tools()

# Inspecting the elevation raster
# describe_raster(map_name="elevation")

# Manual card for r.mapcalc
# get_manual_card(module_name="r_mapcalc")

# Generate the Python script
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
