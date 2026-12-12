import subprocess

path = ""

def setup(app_path:str):
    global path
    path = app_path

def killprog(name: str):
    subprocess.run([path, "/Action", "Close", "Visible:Yes", "Process:"+name])

