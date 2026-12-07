from grass.tools import Tools
tools = Tools()

# Buffer the streams lines by 80 meters (buffer fuses geometries by default)
tools.v_buffer(
    input="streams",
    type="line",
    output="streams_buf80m_tmp",
    distance=80,
)

# Dissolve the buffer polygons into a single (multi)polygon map
tools.v_dissolve(
    input="streams_buf80m_tmp",
    output="distill_streams_buf80m_erase",
)

# Erase the dissolved buffer zones from the census polygons
tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_streams_buf80m_erase",
    btype="area",
    operator="not",
    output="distill_census_minus_streams80m",
)
