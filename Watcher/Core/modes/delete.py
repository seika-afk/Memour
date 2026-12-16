
def mode_delete(metadata_,collection):
    collection.delete(
        where={"source":metadata_["source"]}
    )
    # deleting on basis of source : /userabc/folder1/file.txt
