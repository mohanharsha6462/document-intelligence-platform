def chunk_text(text,size=400,overlap=80):

    chunks=[]
    start=0

    while start<len(text):
        end=start+size
        chunks.append(text[start:end])
        start+=size-overlap

    return chunks