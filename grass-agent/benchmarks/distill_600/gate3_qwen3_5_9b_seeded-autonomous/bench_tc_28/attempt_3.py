from grass.tools import Tools
tools = Tools()

# Copy geology to bench_geology to work on without altering original
tools.v_copy(map="geology", output="bench_geology")

# Populate area_sqm and perimeter_m attributes using v.to.db on the copy
tools.v_to_db(
    map="bench_geology",
    layer="1",
    type="area",
    option="area",
    columns="area_sqm,perimeter_m",
    units="hectares"
)

# Update perimeter to be in meters instead of hectares (convert from hectares to square meters)
tools.v_to_db(
    map="bench_geology",
    layer="1",
    type="area",
    option="perimeter",
    columns="perimeter_m",
    units="meters"
)
