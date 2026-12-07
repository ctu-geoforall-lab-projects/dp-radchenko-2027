from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="hospitals",
    output="distill_hospitals_buf500m",
    type="point",
    distance=500,
)

tools.v_select(
    ainput="census",
    atype="area",
    binput="distill_hospitals_buf500m",
    btype="area",
    output="distill_census_near_hospitals_500m",
    operator="overlap",
)
