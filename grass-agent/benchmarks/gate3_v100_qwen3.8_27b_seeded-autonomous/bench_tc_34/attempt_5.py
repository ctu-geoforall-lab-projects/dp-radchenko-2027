from grass.tools import Tools
tools = Tools()

tools.g_copy(vect="geology@PERMANENT,bench_geology_elevation")

tools.v_rast_stats(
    map="bench_geology_e
