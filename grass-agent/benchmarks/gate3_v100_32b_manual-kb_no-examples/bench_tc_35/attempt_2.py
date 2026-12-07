from grass.tools import Tools
tools = Tools()

tools.v_surf_rst(input="elev_points", zcolumn="z", elevation="bench_interpolated_elevation", tension=40.0, flags="t")
