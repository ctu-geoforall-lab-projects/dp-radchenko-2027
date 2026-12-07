from grass.tools import Tools
tools = Tools()

# Extract census polygons with TOTAL_POP strictly greater than 100
tools.v_extract(
    input="census",
    type="area",
    where="TOTAL_POP > 100",
    output="distill_census_pop_over100",
    overwrite=True,
)
