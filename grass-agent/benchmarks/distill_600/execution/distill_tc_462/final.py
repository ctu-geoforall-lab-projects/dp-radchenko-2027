from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="roadsmajor", output="distill_roadsmajor_buf100m_poly", type="line", distance=100, overwrite=True)
tools.v_buffer(input="railroads", output="distill_railroads_buf100m_poly", type="line", distance=100, overwrite=True)
tools.v_overlay(ainput="distill_roadsmajor_buf100m_poly", atype="area", binput="distill_railroads_buf100m_poly", btype="area", operator="and", output="distill_road_rail_overlap_100m", flags="t", overwrite=True)
