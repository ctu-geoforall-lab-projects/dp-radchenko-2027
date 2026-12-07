from grass.tools import Tools
tools = Tools()

tools.v_to_lines(
    input="zipcodes",
    output="distill_zipcodes_perimeter_lines"
)

tools.v_buffer(
    input="distill_zipcodes_perimeter_lines",
    output="distill_zipcodes_perimeter_buf30m",
    type="line",
    distance=30
)
