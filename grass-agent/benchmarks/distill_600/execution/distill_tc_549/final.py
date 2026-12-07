from grass.tools import Tools
tools = Tools()

tools.v_overlay(
    ainput="geology",
    alayer="1",
    atype="area",
    binput="census",
    blayer="1",
    btype="area",
    operator="and",
    output="distill_geology_census_intersect",
)
