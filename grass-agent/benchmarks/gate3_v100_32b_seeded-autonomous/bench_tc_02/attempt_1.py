from grass.tools import Tools
tools = Tools()
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect", format="degrees", precision="FCELL", zscale=1.0, min_slope=0.0, nprocs=0, memory=300)
