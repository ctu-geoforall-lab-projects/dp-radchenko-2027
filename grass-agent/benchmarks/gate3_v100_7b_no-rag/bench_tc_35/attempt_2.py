from grass.tools import Tools
tools = Tools()

# Interpolate the elevation surface using a tension spline
tools.v_spline(**{"input": "elev_points", "output": "bench_interpolated_elevation"})
