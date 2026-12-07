from grass.tools import Tools
tools = Tools()

tools.g_copy(**{"from": "geology", "to": "bench_geology_copy", "type": "vector"})
