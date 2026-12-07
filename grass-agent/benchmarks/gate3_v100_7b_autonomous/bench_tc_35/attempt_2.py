from grass.tools import Tools
tools = Tools()

# Interpolate continuous elevation surface using tension spline
tools.v_to_rast(input="elev_points@PERMANENT", output="elevation_rast", attribute_column="value", method="tension", flags="g")
