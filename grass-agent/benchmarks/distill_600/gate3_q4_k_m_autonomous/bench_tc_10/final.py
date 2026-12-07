from grass.tools import Tools

tools = Tools()

# The task requires clipping geology polygons (areas) with boundary_region
# polygons. Both inputs are polygonal vector maps.
#
# boundary_region is a single large state boundary polygon; geology is a
# multi-layer map with 10 geology unit area polygons (10 separate feature
# classes/tables).
#
# v.overlay fuses the two maps by default, keeping only the attribute table of
# the first input (geology) and merging geometries. The -t flag transfers
# categories/attributes from the second input (boundary_region) to the fused
# output.
tools.v_overlay(
    ainput="geology",
    atype="area",
    binput="boundary_region",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    overwrite=True,
)
