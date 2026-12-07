from grass.tools import Tools

tools = Tools()

tools.v_select(
    ainput="census",
    atype="area",
    binput="roadsmajor",
    btype="line",
    output="distill_census_on_major_roads",
    operator="intersects",
)

tools.v_db_addcolumn(
    map="distill_census_on_major_roads",
    columns="perim_m double precision",
)

tools.v_to_db(
    map="distill_census_on_major_roads",
    option="perimeter",
    columns="perim_m",
    units="meters",
    overwrite=True,
)

tools.v_db_addcolumn(
    map="distill_census_on_major_roads",
    columns="centroid_elev double precision",
)

tools.v_what_rast(
    map="distill_census_on_major_roads",
    type="centroid",
    raster="elevation",
    column="centroid_elev",
)
