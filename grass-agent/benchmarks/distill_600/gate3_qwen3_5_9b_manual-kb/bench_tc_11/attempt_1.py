from grass.tools import Tools
tools = Tools()
import tempfile
with tempfile.NamedTemporaryFile(suffix='.geojson', delete=False) as f:
    f.write(b'{"type":"FeatureCollection","features":[{"type":"Feature","properties":{"cat":1},"geometry":{"type":"Point","coordinates":[10,10]}},{"type":"Feature","properties":{"cat":2},"geometry":{"type":"Point","coordinates":[10.5,10.5]}}]}')
    geojson_path = f.name
tools.v_import(input=geojson_path, output="points_geojson")
extracted = tools.v_extract(input="points_geojson", cats="1", output="bench_point_cat1")
tool_buffer_250 = tools.v_buffer(input="bench_point_cat1", distance="250", output="bench_point_buffers", overwrite=True)
tool_buffer_750 = tools.v_buffer(input="bench_point_cat1", distance="750", output="bench_point_buffers_750", overwrite=True)
tool_buffer_1000 = tools.v_buffer(input="bench_point_cat1", distance="1000", output="bench_point_buffers_1000", overwrite=True)
tool_buffer_1250 = tools.v_buffer(input="bench_point_cat1", distance="1250", output="bench_point_buffers_1250", overwrite=True)
tool_buffer_1500 = tools.v_buffer(input="bench_point_cat1", distance="1500", output="bench_point_buffers_1500", overwrite=True)
tool_buffer_1750 = tools.v_buffer(input="bench_point_cat1", distance="1750", output="bench_point_buffers_1750", overwrite=True)
tool_buffer_2000 = tools.v_buffer(input="bench_point_cat1", distance="2000", output="bench_point_buffers_2000", overwrite=True)
