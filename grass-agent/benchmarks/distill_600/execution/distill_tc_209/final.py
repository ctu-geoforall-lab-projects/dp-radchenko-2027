from grass.tools import Tools
tools = Tools()

tools.v_clip(input="streets", clip="zipcodes", output="distill_streets_clipped_to_zip")
