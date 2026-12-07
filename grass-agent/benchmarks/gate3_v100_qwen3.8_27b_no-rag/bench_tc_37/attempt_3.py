from grass.tools import Tools
tools = Tools()
tools.r_profile(input="elevation", output="bench_profile_curvature", coordinates="0,0,1000,1000")
