from grass.tools import Tools
tools = Tools()

# Natural logarithm (log base e) of the elevation raster.
# In r.mapcalc, log(x) returns the natural logarithm of x.
tools.r_mapcalc(expression="distill_elev_natural_log_float = log(elevation)")
