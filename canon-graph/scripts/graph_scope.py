from pathlib import PurePosixPath


def is_project_archive(path):
    parts = PurePosixPath(path.replace("\\", "/")).parts
    return parts[:1] == ("projects",) and "_archive" in parts[1:]
