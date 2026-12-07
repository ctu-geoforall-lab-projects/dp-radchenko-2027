from grass.tools import Tools

tools = Tools()

tools.v_surf_idw(
    input="elev_points",
    column="value",
    output="distill_elev_idw_from_pts",
    npoints=12,
    power=2.0,
)
