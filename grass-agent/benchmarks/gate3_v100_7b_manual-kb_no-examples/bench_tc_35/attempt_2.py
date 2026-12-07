from grass.tools import Tools
tools = Tools()

# Interpolate a continuous elevation surface using tension spline
tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation", tension=40.0, smooth=0.1)
