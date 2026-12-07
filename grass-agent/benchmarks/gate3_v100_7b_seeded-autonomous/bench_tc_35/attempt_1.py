from grass.tools import Tools
tools = Tools()

# Interpolate continuous elevation surface using v.surf.rst
tools.v_surf_rst(
    input="elev_points",
    layer="1",
    elevation="bench_interpolated_elevation",
    tension=40.0,
    smooth=0.1,
    npmin=300,
    npmax=700
)
