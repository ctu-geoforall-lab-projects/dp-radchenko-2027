from grass.tools import Tools

tools = Tools()

tools.r_stream_extract(
    elevation="elevation",
    threshold=1000,
    stream_raster="distill_extracted_streams_rast",
    stream_vector="distill_extracted_streams_vect",
)

tools.v_buffer(
    input="distill_extracted_streams_vect",
    type="line",
    output="distill_extracted_streams_buf50m",
    distance=50,
)
