from grass.tools import Tools
tools = Tools()

tools.r_cross(input=["geology", "basins"], output="distill_geology_basins_cross")
