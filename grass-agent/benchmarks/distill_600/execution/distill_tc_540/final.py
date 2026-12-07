from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    distance=200,
    output="distill_fire_zone_200m",
)

tools.v_select(
    ainput="streets",
    atype="line",
    binput="distill_fire_zone_200m",
    btype="area",
    output="distill_streets_in_fire200m",
    operator="intersects",
)

tools.v_db_addcolumn(
    map="distill_streets_in_fire200m",
    columns="seg_len_m double precision",
)

tools.v_to_db(
    map="distill_streets_in_fire200m",
    type="line",
    option="length",
    columns="seg_len_m",
    units="meters",
    overwrite=True,
)
