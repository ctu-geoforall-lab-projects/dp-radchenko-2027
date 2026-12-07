from grass.tools import Tools
tools = Tools()

tools.v_to_lines(
    input="zipcodes",
    output="distill_zipcodes_border_lines",
    method="delaunay",
)

tools.v_buffer(
    input="distill_zipcodes_border_lines",
    output="distill_zipcodes_border_buf40m",
    type="line",
    distance=40,
)
