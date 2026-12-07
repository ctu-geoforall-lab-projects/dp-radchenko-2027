from grass.tools import Tools
tools = Tools()

tools.r_mapcalc(expression="distill_elev_in_feet = elevation * 3.28084")
