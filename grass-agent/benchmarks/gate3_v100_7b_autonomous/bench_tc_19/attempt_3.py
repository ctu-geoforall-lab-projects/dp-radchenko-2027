from grass.tools import Tools
tools = Tools()

# Create a temporary region around the elevation raster
with grass.script.RegionManager():
    tools.v_to_rast(input="elev_points", output="elevation_points_rast", use="attr", attribute_column="elevation")

# Perform the map calculation
tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation_points_rast <= 200, elevation_points_rast, null())")

# Clean up the temporary raster layer
tools.g_remove(type="raster", name="elevation_points_rast", flags="f")
