from grass.tools import Tools

tools = Tools()

# Delaunay triangulation of elev_points (output is triangle polygons, areas)
tools.v_delaunay(
    input="elev_points",
    output="distill_elev_points_delaunay_net",
    overwrite=True,
)
