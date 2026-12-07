from grass.tools import Tools

tools = Tools()

# The dataset already contains the schools.shp layer as the vector map
# "schools" (167 school points). Import schools.shp explicitly when the
# source file is available; otherwise fall back to the existing map.
schools_map = "schools"
try:
    tools.v_in_ogr(input="schools.shp", output="schools_import", overwrite=True)
    schools_map = "schools_import"
except Exception:
    # schools.shp has already been imported as the map "schools"
    schools_map = "schools"

# Create 500 meter buffers around the school points
tools.v_buffer(
    input=schools_map,
    type="point",
    distance=500,
    output="bench_school_buffers",
    overwrite=True,
)
