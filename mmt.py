import subprocess

path=""

def setup(mmt_path="./MultiMonitorTool.exe"):
    global path
    path = mmt_path

def create_csv(filename="monitors.csv"):
    global path
    subprocess.run([path, "/scomma", filename])

def disable(dev_path:str):
    global path
    subprocess.run([path, "/disable", dev_path])

def enable(dev_path:str):
    global path
    subprocess.run([path, "/enable", dev_path])

def move_prg(app_name:str, display_target:str):
    global path
    subprocess.run([path, "/MoveWindow", display_target, "Process", app_name])

def move_all(display_source:str, display_target:str):
    global path
    subprocess.run([path, "/MoveWindow", display_source, "All", display_target])

if __name__ == "__main__":
    create_csv("test.csv")