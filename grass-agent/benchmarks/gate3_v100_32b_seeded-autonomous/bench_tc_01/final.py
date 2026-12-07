from grass.tools import Tools
tools = Tools()
tools.v_buffer(input="streams", output="bench_streams_buffer", distance=200, type="line", flags="t")
