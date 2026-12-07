from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="zipcodes,distill_zipcodes_compact_fd", overwrite=True)

tools.v_db_addcolumn(
    map="distill_zipcodes_compact_fd",
    columns="compact_idx double precision,fractal_dim double precision",
)

tools.v_to_db(
    map="distill_zipcodes_compact_fd",
    type="centroid",
    option="compact",
    columns="compact_idx",
    overwrite=True,
)

tools.v_to_db(
    map="distill_zipcodes_compact_fd",
    type="centroid",
    option="fd",
    columns="fractal_dim",
    overwrite=True,
)
