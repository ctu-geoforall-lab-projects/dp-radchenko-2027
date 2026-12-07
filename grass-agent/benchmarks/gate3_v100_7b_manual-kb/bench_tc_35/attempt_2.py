from grass.tools import Tools
tools = Tools()

# Interpolate elevation surface using tension spline
tools.v_surf_rst(input="elev_points", elevation="bench_interpolated_elevation", tension=50.0)
