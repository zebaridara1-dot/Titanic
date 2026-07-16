import os

def split_mp4_to_m3u8(input_file, chunk_size_mb=2):
    print("Converting movie to HLS m3u8... Please wait...")
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found!")
        return
        
    chunk_size = 1024 * 1024 * chunk_size_mb
    part = 0
    
    with open(input_file, 'rb') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            # Create the small video segments
            with open(f"index{part}.ts", 'wb') as chunk_file:
                chunk_file.write(chunk)
            part += 1
            
    # Create the main m3u8 index file
    with open("index.m3u8", "w") as m3u8:
        m3u8.write("#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-TARGETDURATION:10\n#EXT-X-MEDIA-SEQUENCE:0\n")
        for i in range(part):
            m3u8.write(f"#EXTINF:10.0,\nindex{i}.ts\n")
        m3u8.write("#EXT-X-ENDLIST\n")
    print(f"Successfully created index.m3u8 and {part} segments!")

split_mp4_to_m3u8("movie.mp4")