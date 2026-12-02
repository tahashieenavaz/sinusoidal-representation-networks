import glob
import uuid
import os

files = glob.glob("webp/*.webp")


with open("metadata.csv", "w") as handler:
    handler.write("id,filename,loss,dimension,depth\n")
    refined_data = map(lambda x: x.replace("webp/", "").replace(".webp","").split("_"), files)

    for index, row in enumerate(refined_data):
        original_filename = files[index]
        filename = uuid.uuid4()
        filepath = f"webp/{filename}.webp"
        os.rename(original_filename, filepath)
        loss = row[0].split("-")[1]
        dimension = row[1].split("-")[1]
        depth = row[2].split("-")[1]
        handler.write(f"{index + 1},{filename},{loss},{dimension},{depth}\n")
