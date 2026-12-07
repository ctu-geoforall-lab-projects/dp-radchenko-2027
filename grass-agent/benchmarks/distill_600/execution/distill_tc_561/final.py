from grass.tools import Tools
tools = Tools()

tools.v_clip(input="streams", clip="boundary_region", output="distill_streams_in_region_clip")
