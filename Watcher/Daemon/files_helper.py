from datetime import datetime
from pathlib import Path


def generate_metadata(source, path):
    file_path = Path(path)
    metadata={
        "source": str(source),
        "filetype": file_path.suffix.removeprefix("."),
        "filename": str(file_path),
        "date": datetime.now().isoformat(),
    }
    return metadata

def _file_and_metadata(root, path):
    full_path = Path(root) / path
    return full_path, generate_metadata(full_path, path)


def gen_add(root,path,status):
    mode=0
    full_path, metadata = _file_and_metadata(root, path)
    content = full_path.read_text()
    return (content,metadata,mode)


def gen_modify(root,path,status):
    mode=1
    full_path, metadata = _file_and_metadata(root, path)
    content = full_path.read_text()
    return (content,metadata,mode)


def gen_delete(root,path,status):
    mode=2
    _, metadata = _file_and_metadata(root, path)
    return (metadata,mode)
