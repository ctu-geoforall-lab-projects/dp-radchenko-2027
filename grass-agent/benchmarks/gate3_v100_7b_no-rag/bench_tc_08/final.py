from grass.tools import Tools
tools = Tools()

# Calculate viewshed from the given coordinate
tools.v_distance(from_="elev_points", to="elev_points", output="distance", upload="cat")

# Create a binary viewshed based on the distance
tools.r_mapcalc(expression="bench_viewshed = if(distance <= 1000, 1, 0)")
