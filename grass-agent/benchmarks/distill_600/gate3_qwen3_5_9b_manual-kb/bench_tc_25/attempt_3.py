from grass.tools import Tools
tools = Tools()
tools.g_copy(vector={"from": "geology"}, to="bench_geology_copy", overwrite=True)
