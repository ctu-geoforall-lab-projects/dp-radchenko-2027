from grass.tools import Tools

tools = Tools()

tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="zipcodes",
    blayer="1",
    btype="area",
    operator="or",
    output="distill_geol_zip_union",
    olayer="1,0,0",
    overwrite=True,
)
