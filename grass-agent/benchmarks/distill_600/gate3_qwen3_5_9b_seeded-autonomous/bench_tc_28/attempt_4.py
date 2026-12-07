from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map to avoid modifying original data
tools.v_copy(map="geology", output="bench_geology")

# Upload area in square meters (option=area gives sq.m automatically if units=meters)
tools.v_to_db(
    map="bench_geology",
    layer="1",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters"
)

# Upload perimeter in meters (option=perimeter gives linear meters automatically if units=meters)
tools.v_to_db(
    map="bench_geology",
    layer="1",
    type="centroid",
    option="perimeter",
    columns="perimeter_m",
    units="meters"
)
