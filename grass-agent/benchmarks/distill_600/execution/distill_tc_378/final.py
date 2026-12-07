from grass.tools import Tools
tools = Tools()

tools.r_neighbors(input="elevation", output="distill_elev_median7x7", size=7, method="median")
