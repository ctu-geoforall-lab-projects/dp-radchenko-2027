from grass.tools import Tools
tools = Tools()
import grass.script

# Set computational region to current to ensure we work within defined bounds
# No temporary region management needed unless task requires altering resolution/extent beyond current region
# The task is simply a mask creation from an existing raster, which respects the active region's mask behavior.

# Create binary mask: 1 where lakes exist (value > 0), 0 elsewhere
# Using the neighborhood modifier syntax not needed here since we just use the map itself.
# Use if() function to ensure clean 0/1 output considering potential NULLs in input data
# Expression logic: if(lakes > 0, 1, 0) handles both valid lake cells and non-lake cells.
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes@PERMANENT > 0, 1, 0)")
