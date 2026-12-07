from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="zipcodes,distill_zipcodes_shape_index", overwrite=True)
tools.v_db_addcolumn(
    map="distill_zipcodes_shape_index",
    columns="area_m2 double precision,perim_m double precision,compact_idx double precision",
)
tools.v_to_db(
    map="distill_zipcodes_shape_index",
    option="area",
    columns="area_m2",
    units="meters",
    type="centroid",
    overwrite=True,
)
tools.v_to_db(
    map="distill_zipcodes_shape_index",
    option="perimeter",
    columns="perim_m",
    units="meters",
    type="centroid",
    overwrite=True,
)
tools.db_execute(
    sql="UPDATE distill_zipcodes_shape_index SET compact_idx = perim_m / sqrt(area_m2)"
)
