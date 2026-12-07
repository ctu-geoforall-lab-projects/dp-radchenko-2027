from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="streams", distance=200, output="bench_streams_buffer", option="area")
