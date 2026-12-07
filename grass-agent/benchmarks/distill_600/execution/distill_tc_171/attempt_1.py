from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="streams",
    type="line",
    distance=75,
    output="distill_streams_riparian_75m",
    overwrite=True,
)

tools.v_overlay(
    ainput="distill_streams_riparian_75m",
    atype="area",
    binput="zipcodes",
    btype="area",
    operator="and",
    output="distill_zipcodes_riparian_zones",
    overwrite=True,
)
