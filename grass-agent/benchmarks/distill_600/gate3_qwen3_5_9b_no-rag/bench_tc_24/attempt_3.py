from grass.tools import Tools
tools = Tools()
import grass.script

# Check if the input raster 'lakes' exists before attempting calculation
if not tools.r_info(raster="lakes") is None:
    # Define the expression to create a binary mask where lake cells are 1 and null/no-data is 0.
    # The logic (lakes != null) ensures we filter out empty cells, setting them to 0.
    # We use r.mapcalc with a single 'expression' argument referencing the 'lakes' raster directly.
    tools.r_mapcalc(expression="bench_lakes_mask = if(lakes != null(), 1, 0)")
else:
    raise ValueError("Input raster 'lakes' not found in current location.")
