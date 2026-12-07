from grass.tools import Tools

tools = Tools()

tools.v_extract(
    input="census",
    type="area",
    where="AREA > 5000000",
    output="distill_census_large_tracts",
    overwrite=True,
)
