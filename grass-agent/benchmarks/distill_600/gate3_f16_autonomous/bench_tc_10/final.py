from grass.tools import Tools

tools = Tools()

# The task requires clipping geology (polygon) with boundary_region (polygon).
# Both inputs are available vector maps in the dataset.
tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="boundary_region",
    blayer="1",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
)
