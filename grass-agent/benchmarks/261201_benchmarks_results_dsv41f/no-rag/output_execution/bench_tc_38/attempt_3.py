from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_region(raster="elevation")
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect", format="degrees")
tools.r_univar(map="slope", stdout_=None) if False else None
