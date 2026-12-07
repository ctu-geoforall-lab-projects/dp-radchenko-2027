from grass.tools import Tools
tools = Tools()

tools.v_to_lines(
    input="census",
    output="distill_census_bndry_lines",
)

tools.v_category(
    input="distill_census_bndry_lines",
    output="distill_census_lines_with_cat",
    layer="1",
    type="line",
    option="add",
    cat=1,
    step=1,
)
