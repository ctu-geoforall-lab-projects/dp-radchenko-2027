from grass.tools import Tools

tools = Tools()

# Extract census polygons where TOTAL_POP > 50
tools.v_extract(
    input="census",
    type="area",
    where="TOTAL_POP > 50",
    output="distill_census_pop_gt50",
    overwrite=True,
)
