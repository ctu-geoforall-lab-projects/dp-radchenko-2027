from grass.tools import Tools
tools = Tools()

# Create a vector layer with distances to the nearest hospital
tools.v_distance(
    from_layer="schools",
    to_layer="hospitals",
    output="schools_hospitals",
    upload="dist"
)

# Rename the column to 'dist' and write the result to bench_schools_distance
tools.v_export(
    input="schools_hospitals",
    output="bench_schools_distance",
    columns=["school_id, dist"]
)
