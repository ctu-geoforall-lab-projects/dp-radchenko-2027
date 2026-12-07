from grass.tools import Tools
tools = Tools()
tools.v_copy(input="geology", output="bench_geology_metrics")
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", units="meters", overwrite=True)
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", units="meters", overwrite=True)
