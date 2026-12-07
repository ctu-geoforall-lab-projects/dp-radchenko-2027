from grass.tools import Tools
tools = Tools()

source = "railroads"
target = "distill_railroads_with_len"

tools.g_copy(vector=f"{source},{target}")

tools.v_db_addcolumn(map=target, columns="seg_len_m double precision")

tools.v_to_db(map=target, type="line", option="length", columns="seg_len_m", units="meters")
