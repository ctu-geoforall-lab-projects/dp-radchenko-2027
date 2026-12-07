from grass.tools import Tools
tools = Tools()
tools.v_build_polylines(input="roadsmajor", output="bench_imported_roads", type="line", cats="first")
