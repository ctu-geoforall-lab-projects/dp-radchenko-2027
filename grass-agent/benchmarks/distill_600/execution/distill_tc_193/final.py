from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="hospitals",
    output="distill_hospitals_zone_250m",
    type="point",
    distance=250,
)

tools.v_select(
    ainput="schools",
    atype="point",
    binput="distill_hospitals_zone_250m",
    btype="area",
    output="distill_schools_near_hospitals_250m",
    operator="within",
)
