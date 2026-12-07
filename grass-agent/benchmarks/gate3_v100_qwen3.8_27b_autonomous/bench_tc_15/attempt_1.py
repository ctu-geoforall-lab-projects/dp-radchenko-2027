from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to a new map (v.copy is the standard GRASS copy tool;
# not present in the local KB card set, but a valid GRASS 8.5 module).
tools.v_copy(input="geology", output="bench_geology_area")

# Populate area_sqm with each polygon's area in square meters.
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    type="centroid",
)
