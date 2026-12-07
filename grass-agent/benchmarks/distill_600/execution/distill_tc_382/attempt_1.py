from grass.tools import Tools

tools = Tools()

tools.v_clip(
    input="railroads",
    clip="zipcodes",
    output="distill_railroads_in_zips",
)
