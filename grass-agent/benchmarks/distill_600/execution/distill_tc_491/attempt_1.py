from grass.tools import Tools
tools = Tools()

tools.v_delaunay(
    input="firestations",
    output="distill_firestations_delaunay_mesh",
    overwrite=True,
)
