# Static-analysis fixtures only. Do not execute.
import os
import subprocess
import pickle
import sqlite3
from flask import request

def shell_injection():
    value = request.args.get("cmd", "")
    subprocess.run("echo " + value, shell=True)

def os_system_injection():
    value = request.args.get("path", "")
    os.system("cat " + value)

def unsafe_deserialization(blob):
    return pickle.loads(blob)

def sql_injection(connection, user_value):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE name = '%s'" % user_value)
    return cursor.fetchall()

def dynamic_code(user_value):
    exec(user_value)

def unsafe_yaml(stream):
    import yaml
    return yaml.load(stream, Loader=yaml.Loader)
