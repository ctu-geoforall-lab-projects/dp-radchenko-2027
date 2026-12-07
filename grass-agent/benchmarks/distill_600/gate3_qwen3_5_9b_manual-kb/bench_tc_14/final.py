from grass.tools import Tools
tools = Tools()
output = "bench_roads_clean"
input_map = "roadsmajor"
threshold = 1
type_param = "line,boundary"
cleaning_sequence = ["rmdupl", "snap"]
tools.v_clean(input=input_map, output=output, tool=cleaning_sequence, type=type_param, threshold=[0.0, threshold])
