from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect
slope_aspect_output = "elevation_slope_aspect"
tools.r_slope_aspect(elevation="elevation", slope=slope_aspect_output, aspect=None, format="degrees", precision="FCELL", zscale=1.0, min_slope=0.0, nprocs=0, memory=300)

# Calculate profile curvature
tools.r_profile(input=slope_aspect_output, output="bench_profile_curvature", coordinates="641712,226095,641546,224138,641546,222048,641049,221186", file=None, resolution=None, null_value="*", units=None, format="plain", color_format=None, separator="comma", flags=None, overwrite=None, verbose=None, quiet=None, superquiet=None)
