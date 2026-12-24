from pathlib import PurePosixPath


def is_project_archive(path):
    parts = PurePosixPath(path.replace("\\", "/")).parts
    return parts[:1] == ("projects",) and "_archive" in parts[1:]


def is_character_kit_table(header):
    return [cell.strip().lower() for cell in header[:2]] == ['char_id', 'manual_id']
