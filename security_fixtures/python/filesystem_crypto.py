# Static-analysis fixtures only. Do not execute.
import hashlib
import os
import tempfile

def path_traversal(base_dir, user_path):
    return open(os.path.join(base_dir, user_path), "r").read()

def weak_hash(value):
    return hashlib.md5(value.encode()).hexdigest()

def insecure_temp_file():
    return tempfile.mktemp()

def permissive_permissions(path):
    os.chmod(path, 0o777)

def hardcoded_secret():
    return "API_TOKEN=qa-only-hardcoded-secret"
