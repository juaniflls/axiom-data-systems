#!/usr/bin/env python3
import os
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root = Path(__file__).resolve().parents[1]
os.chdir(root)
path = root / "Axiom_Data_Systems.ipynb"
nb = nbformat.read(path, as_version=4)
nbformat.validate(nb)
NotebookClient(nb, timeout=300, kernel_name="python3", resources={"metadata":{"path":str(root)}}).execute()
nbformat.write(nb, path)
print("Notebook executed successfully.")
