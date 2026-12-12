import subprocess

path=""

def setup(ncmd_path:str):
    global path
    path = ncmd_path

def waitprocess(name:str):
    subprocess.run([path, "waitprocess", name])

def maximise_app(name:str):
    subprocess.run([path, "win", "max", "process", name])

def minimise_app(name:str):
    subprocess.run([path, "win", "min", "process", name])