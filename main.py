import os
from pathlib import Path
import subprocess
import sys

pathGivenToFile = input("Path to the file: ").strip().strip('"').strip("'")
nameOfVariable = input("Name of variable to track: ")

if os.path.exists(pathGivenToFile):
    if os.path.isfile(pathGivenToFile):
        print("File found!")
    else:
        print("Only file type supported!")
        sys.exit(0)
else:
    print("Invalid path!")
    sys.exit(0)

editlines = []

with open(pathGivenToFile, "r") as f:
    lines = f.readlines()

    for i, line in enumerate(lines, start=1):
        if nameOfVariable in line:
            editlines.append(i)

        if "print(" in line:
            lines[i - 1] = line + "#####"

for i in range(len(editlines) - 1, -1, -1):
    currentline = lines[editlines[i] - 1]

    indentation = len(currentline) - len(currentline.lstrip())
    indentationnext = len(lines[editlines[i]]) - len(lines[editlines[i]].lstrip())

    val = " " * max(indentation, indentationnext)

    val += f'print("Value of variable at line {str(editlines[i] + i + 1)}. is ", {nameOfVariable}) \n'  # +i {new print line added} + 1 {index starts at 0 not 1, to accomodate that}

    lines.insert(editlines[i], val)

for i in range(len(lines)):
    if lines[i].endswith("#####"):
        lines[i] = "# \n"

with open("intermediate.py", "w") as f:
    f.writelines(lines)

subprocess.run(["python3", "intermediate.py"])
subprocess.run(["del", "/q", "intermediate.py"], shell=True, check=True)

print("Excution finished...")
