from grass.tools import Tools

tools = Tools()

# Buffer the railroad lines by 100 meters (v.buffer fuses overlapping buffers)
tools.v_buffer(
    input="railroads",
    type="line",
    distance=100,
    output="railroads_buf100m_tmp",
)

# Dissolve the buffered geometries into a single zone
tools.v_dissolve(
    input="railroads_buf100m_tmp",
    output="distill_railroads_buf100m_zone",
)

# Select census polygons that spatially overlap the 100 m railroad buffer
tools.v_select(
    ainput="census",
    atype="area",
    binput="distill_railroads_buf100m_zone",
    btype="area",
    operator="overlap",
    output="distill_census_near_rail100m",
)
