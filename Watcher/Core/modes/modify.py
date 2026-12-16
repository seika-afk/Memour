
from Watcher.Core.modes.add import mode_add
from Watcher.Core.modes.delete import mode_delete

def mode_modify(text_,total_count,metadata_,usable_id,collection):
    # Delete changed file
    mode_delete(metadata_,collection)
    # add the content
    mode_add(text_,total_count,metadata_,usable_id,collection)
