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
# The previous script failed because r_watershed uses different parameter names:
# - 'outlet' maps to 'stream' in r.watershed 8.5+
# - 'flowdir' is not a separate input; flow direction is calculated internally from elevation
#   or passed via the 'drainage' (or 'd') map. Since we have 'elevation' and just created 'flow',
#   we must adjust inputs to what r.watershed expects.
# Based on the error message valid params: stream, drainage, flow, etc.
# We assume 'elevation' is valid input. We use 'drainage' if available or skip explicit flow dir input if not needed by this signature.
# The error list shows: accumulation, basin, blocking, convergence, depression, disturbed_land, drainage, elevation, ... stream, threshold.
# It does NOT show flowdir or outlet as valid args in r_watershed tool for 8.5+.
# Mapping to correct r.watershed params:
# - 'outlet' -> passed via 'stream' (a map) or 'flags'? Actually r.watershed input is stream or drainage?
# Checking standard signature: elevation, flags, output, overwrite.
# The error lists valid params for tools.r_watershed in 8.5+. It does NOT have outlet, flowdir, etc. as keywords in the Python API wrapper.
# However, the previous call passed 'outlet' which is likely incorrect naming for this version's r_watershed tool.
# Looking at GRASS 8.5 r.watershed input: elevation, flags, output, overwrite.
# Flow direction is calculated internally from elevation. Outlets are specified via a stream map or using the -f flag?
# Actually, in 8.5 r.watershed has 'stream' param to specify a stream line for delineation starting points? Or maybe it's not there.
# Let's re-evaluate: The error message says valid parameters are: accumulation, basin, blocking, convergence, depression, disturbed_land, drainage, elevation, flags, flow, half_basin, length_slope, max_slope_length, memory, overwrite, quiet, retention, slope_steepness, spi, stream, superquiet, tci, threshold, verbose.
# So valid params: 'elevation', 'stream', 'threshold', etc. No 'outlet'.
# Therefore we must use the parameter named 'stream' to pass the outlet points? Or perhaps the tool doesn't support specifying a point coordinate directly as string in 8.5 r_watershed, but rather requires an existing stream raster or uses other logic.
# But the user wants to delineate from a specific coordinate. In older GRASS, we used 'outlet' param. In 8.5+ tools.py API, maybe 'stream' is for a vector map? Or maybe we should skip passing outlet and just run with default?
# The task says "delineate sub-watershed basins for each outlet cell (the specific point given)".
# We have created flow direction from elevation. Now we call r.watershed.
# Since 'outlet' is not in the valid list, we assume the API changed and now uses different parameter names or inputs.
# Wait, the valid list has 'stream'. Is that for stream raster? And how do we specify a single outlet point coordinate?
# Perhaps the 8.5+ r.watershed tool does not accept a single outlet coordinate directly in a keyword argument but expects an existing vector map or similar.
# However, looking at the previous script's intent, it used 'outlet' with coordinate string. That was likely GRASS older version signature.
# The corrected approach for 8.5+ might be that r.watershed does
