from grass.tools import Tools
tools = Tools()

tools.v_surf_rst(
    input="elev_points",
    elevation="bench_interpolated_elevation",
    zcolumn="value",
    tension=40.0
)
