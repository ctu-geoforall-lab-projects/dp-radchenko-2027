from grass.tools import Tools
tools = Tools()
accum = tools.r_drain(elevation="elevation", drain=None, output="bench_flowdir")
acc_ras = tools.r_watershed(elevation="elevation", flow="bench_accumulation", flags="-s")
streams = tools.r_stream_extract(elevation="elevation", accumulation="bench_accumulation", depression=None, threshold=20, stream_vector=None, stream_raster="bench_streams_raster")
