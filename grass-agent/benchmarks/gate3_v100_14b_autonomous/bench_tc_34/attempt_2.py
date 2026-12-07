from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster
elevation_info = tools.r_info(map="elevation")

# Inspect the geology vector
geology_info = tools.v_info(map="geology")

# Get the manual card for v.vect.stats
v_vect_stats_card = tools.get_manual_card(module_name="v.vect.stats")

# Calculate the mean elevation for each geology polygon
tools.v_vect_stats(
    map="geology",
    column="cat",
    type="area",
    stat="mean",
    method="area",
    cover="elevation",
    prefix="mean_elevation",
    output="bench_geology_elevation"
)
