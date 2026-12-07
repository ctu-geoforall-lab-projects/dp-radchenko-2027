from grass.tools import Tools

tools = Tools()

# Clip geology polygons by boundary_region using the "and" operator.
# v.overlay -t transfers attributes from both input maps (geology: ainput,
# boundary_region: binput), so the resulting attribute table has columns
# prefixed with "a_" and "b_", respectively. The "-t" flag is required to
# ensure that attribute values are transferred correctly.
tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="boundary_region",
    blayer="1",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
    snap=1e-8,
    flags="t",
    overwrite=True,
)
