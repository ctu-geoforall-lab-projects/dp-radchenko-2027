from grass.tools import Tools
tools = Tools()

# Create a 90 m buffer around the railroad lines
tools.v_buffer(
    input="railroads",
    output="railroads_buf90m",
    type="line",
    distance=90,
)

# Dissolve the buffer polygons into a single (multi)polygon
tools.v_dissolve(
    input="railroads_buf90m",
    output="distill_railroads_buf90m_erase",
)

# Erase the railroad buffer zones from the census polygons
tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_railroads_buf90m_erase",
    btype="area",
    operator="not",
    output="distill_census_minus_rail90m",
)
