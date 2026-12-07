from grass.tools import Tools
import grass.script

tools = Tools()

# Create a temporary region manager context to ensure original region settings are restored after the operation
with grass.script.RegionManager():
    # Multiply elevation raster by 2 and save to bench_elevation_double
    tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
