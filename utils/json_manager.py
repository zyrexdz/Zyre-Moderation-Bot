import copy
import json
import os
import tempfile
import logging

logger = logging.getLogger(__name__)

data_cache = {}

def _atomic_write(the_file, data):
    directory = os.path.dirname(os.path.abspath(the_file)) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp_", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, the_file)
    finally:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass

def setup_data(the_file, start_stuff):
    if not os.path.exists(the_file):
        _atomic_write(the_file, start_stuff)
        data_cache[the_file] = copy.deepcopy(start_stuff)
        logger.info(f"Created {the_file} with default data")

def read_data(the_file):
    try:
        if not os.path.exists(the_file):
            data_cache.pop(the_file, None)
            return {}
        with open(the_file, 'r', encoding="utf-8") as f:
            data = json.load(f)
        data_cache[the_file] = data
        return copy.deepcopy(data)
    except Exception as e:
        logger.error(f"Error loading {the_file}: {e}")
        return {}

def write_data(the_file, data):
    try:
        _atomic_write(the_file, data)
        data_cache[the_file] = copy.deepcopy(data)
    except Exception as e:
        logger.error(f"Error saving {the_file}: {e}")

word_cache = None

def get_words(the_file):
    global word_cache
    if word_cache is not None:
        return word_cache
        
    try:
        with open(the_file, "r") as f:
            words = [line.strip().lower() for line in f if line.strip()]
            word_cache = words
            return words
    except FileNotFoundError:
        logger.warning(f"{the_file} not found, returning empty list")
        return []

import re as _re

def safe_backup_path(base_dir, name):
    if not isinstance(name, str):
        return None
    cleaned = _re.sub(r"[^A-Za-z0-9 _-]", "", name).strip()
    if not cleaned or cleaned in (".", ".."):
        return None
    cleaned = cleaned[:80]
    root = os.path.abspath(base_dir)
    candidate = os.path.abspath(os.path.join(root, f"{cleaned}.json"))
    if os.path.commonpath([root, candidate]) != root:
        return None
    return candidate
