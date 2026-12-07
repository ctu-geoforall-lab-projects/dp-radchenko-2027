from grass.tools import Tools
tools = Tools()

# Clean the elevation points vector map
tools.v_clean(
    input="elev_points",
    output="cleaned_elev_points",
    tool="break,rmdupl",
    threshold=[0, 0]
)

# Interpolate the continuous elevation surface
tools.v_surf_rst(
    input="cleaned_elev_points",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=0.1,
    segmax=40,
    npmin=300,
    dmin=5.0,
    dmax=100.0
)
