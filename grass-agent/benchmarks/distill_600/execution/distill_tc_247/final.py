from grass.tools import Tools
tools = Tools()

tools.v_extract(input="census", type="area", where="TOTAL_POP > 50", output="distill_census_pop_over50", overwrite=True)
tools.v_extract(input="distill_census_pop_over50", type="centroid", output="distill_census_pop_over50_pts", overwrite=True)
