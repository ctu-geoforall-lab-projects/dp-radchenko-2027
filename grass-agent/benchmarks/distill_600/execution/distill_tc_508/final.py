from grass.tools import Tools
tools = Tools()

tools.v_to_points(
    input="roadsmajor",
    layer="1",
    type="line",
    output="distill_roadsmajor_vertex_pts",
    use="vertex",
    overwrite=True,
)
