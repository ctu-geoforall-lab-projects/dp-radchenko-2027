from grass.tools import Tools
tools = Tools()

tools.v_to_lines(input="zipcodes", output="distill_zipcodes_outline_vecs")
tools.v_buffer(input="distill_zipcodes_outline_vecs", output="distill_zipcodes_outline_buf35m", type="line", distance=35)
