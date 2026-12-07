from grass.tools import Tools
tools = Tools()

tools.r_to_vect(input="basins", output="distill_basins_polygons", type="area", flags="s")
