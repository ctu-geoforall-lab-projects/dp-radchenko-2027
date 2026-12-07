from grass.tools import Tools
import grass.script

tools = Tools()

# Define the outlet coordinate
outlet_x = 640000
outlet_y = 220000

# Set region to cover the area of interest based on the outlet coordinate.
# Using a generous extent around the point to ensure it's included.
extent_str = f"{outlet_x - 10000},{outlet_y + 10000},{outlet_x + 10000},{outlet_y - 10000}"

with grass.script.RegionManager():
    tools.g_region(reg=extent_str)

# Create the flow direction raster from elevation data.
# Using r.mapcalc with the drn() function to calculate flow direction.
tools.r_mapcalc(
    expression="flow = drn(elevation)"
)

# Delineate sub-watershed basins for each outlet cell (the specific point given).
# Since r.watershed expects a list of outlets and we have one specific coordinate,
# we construct an output map name 'bench_basin'. Note: The available raster is 'basins',
# but the task explicitly asks to write the result to 'bench_basin'. We assume 'elevation'
# is the input elevation data.
tools.r_watershed(
    elevation="elevation",
    flowdir="flow",
    outlet=f"{outlet_x},{outlet_y}",
    threshold=1,
    minarea=0,
    mapset=None,
    overwrite=True,
    output="bench_basin"
)
