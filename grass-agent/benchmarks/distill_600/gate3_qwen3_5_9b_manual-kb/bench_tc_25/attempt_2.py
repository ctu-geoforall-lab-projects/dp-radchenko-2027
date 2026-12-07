from grass.tools import Tools
tools = Tools()
tools.g_copy(vect={"from": "geology"}, overwrite=True, output="bench_geology_copy")
