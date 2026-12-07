from grass.tools import Tools
tools = Tools()

# Clean the road network vector by removing duplicate line segments and snapping nodes with a 1-meter threshold
temp_output = "roadsmajor_cleaned"
tools.v_clean(input="roadsmajor", output=temp_output, tool=["rmdupl", "snap"], threshold=[0, 1], flags="c")
tools.v_clean(input=temp_output, output="bench_roads_clean", tool="rmdupl", flags="c")
