from grass.tools import Tools

tools = Tools()

# Delaunay triangulation (areas) from the hospitals points map
tools.v_delaunay(
    input="hospitals",
    output="distill_hospitals_delaunay_mesh",
    overwrite=True,
)
