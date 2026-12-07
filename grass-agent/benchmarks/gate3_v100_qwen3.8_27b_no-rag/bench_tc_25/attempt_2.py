from grass.tools import Tools
tools = Tools()
tools.g_copy(**{"type": "vector", "from": "geology", "to": "bench_geology_copy"})
