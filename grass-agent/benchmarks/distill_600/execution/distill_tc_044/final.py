from grass.tools import Tools
tools = Tools()

# Clip streets (line features) to the zipcodes polygon extent.
# v.overlay with operator="and" performs a simple clipping of lines (ainput, A)
# by areas (binput, B), keeping only the portions of streets inside zipcodes.
tools.v_overlay(
    ainput="streets",
    atype="line",
    binput="zipcodes",
    btype="area",
    operator="and",
    output="distill_streets_in_zipcodes",
    overwrite=True,
)
