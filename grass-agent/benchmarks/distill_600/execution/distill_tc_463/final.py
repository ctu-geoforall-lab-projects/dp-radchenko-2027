from grass.tools import Tools
tools = Tools()

tools.v_import(
    input="dense_forest.geojson",
    output="distill_dense_forest_areas",
)

tools.v_overlay(
    ainput="census",
    alayer="1",
    atype="area",
    binput="distill_dense_forest_areas",
    blayer="1",
    btype="area",
    operator="and",
    output="distill_census_in_dense_forest",
    olayer="1,0,0",
)
