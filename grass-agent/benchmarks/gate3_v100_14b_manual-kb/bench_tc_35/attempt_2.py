from grass.tools import Tools
tools = Tools()

# Import the elevation points vector map
tools.v_surf_rst(
    input="elev_points",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=0.1,
    segmax=40,
    npmin=300,
    dmin=5.0,
    dmax=100.0
)
