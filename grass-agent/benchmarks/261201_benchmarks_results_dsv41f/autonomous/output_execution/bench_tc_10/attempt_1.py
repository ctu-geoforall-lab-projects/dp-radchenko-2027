from grass.tools import Tools
tools = Tools()

# Inspect whether boundary_region has an attribute table; if not, copy it to a
# temporary map and add a dummy attribute table so clipping ("and") has A-columns.
try:
    tools.v_info(map="boundary_region", layer="1", flags="c", format="json")
    boundary_input = "boundary_region"
except Exception:
    boundary_input = "boundary_region_tmp"
    tools.v_in_ident(input="boundary_region", output=boundary_input)
    tools.v_info(map=boundary_input, format="json")
    tools.v_db_addtable(map=boundary_input)
    tools.v_db_addcolumn(map=boundary_input, columns="bid integer")

# Overlay: clip geology polygons (A) with the region boundary (B)
tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput=boundary_input,
    blayer="1",
    btype="area",
    operator="and",
    output="bench_geology_clipped",
    olayer="1,0,0",
    snap=1e-8,
    overwrite=True,
)
