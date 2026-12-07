from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="firestations", output="distill_firestations_buf300m", distance=300, type="point")
tools.v_dissolve(input="distill_firestations_buf300m", output="distill_firestations_buf300m_poly")
tools.v_clip(input="streets", clip="distill_firestations_buf300m_poly", output="distill_streets_in_fire300m")
