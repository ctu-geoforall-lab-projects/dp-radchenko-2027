from grass.tools import Tools
tools = Tools()

tools.v_extract(input="schools", type="point", where="GLEVEL = 'E'", output="distill_elementary_schools_pts")
