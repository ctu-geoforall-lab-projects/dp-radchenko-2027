from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="schools", output="distill_schools_buf250m_tmp", type="point", distance=250)
tools.v_dissolve(input="distill_schools_buf250m_tmp", output="distill_schools_buf250m_zone")
tools.v_select(ainput="streets", atype="line", binput="distill_schools_buf250m_zone", btype="area", output="distill_streets_near_schools_250m", operator="intersects")
