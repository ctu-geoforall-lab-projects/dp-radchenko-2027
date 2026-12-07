from grass.tools import Tools

tools = Tools()

tools.v_clip(
    input="streams",
    clip="zipcodes",
    output="distill_streams_clipped_zips",
)
