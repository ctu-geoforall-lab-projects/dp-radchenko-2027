from grass.tools import Tools

tools = Tools()

buffer_tmp = "distill_schools_buf500m_tmp"
zones = "distill_schools_buf500m_zones"
clipped_streets = "distill_streets_within_school500m"

tools.v_buffer(
    input="schools",
    output=buffer_tmp,
    distance=500,
    type="point",
    overwrite=True,
)

tools.v_dissolve(
    input=buffer_tmp,
    output=zones,
    overwrite=True,
)

tools.v_clip(
    input="streets",
    clip=zones,
    output=clipped_streets,
    overwrite=True,
)
