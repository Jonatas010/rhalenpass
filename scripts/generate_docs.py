"""
Documentation Generator Script.

This script parses the python files in the RhalenPass package,
extracts the docstrings from modules, classes, and methods,
and writes them into a step-by-step markdown file in the `docs` folder.
"""

import os
import ast

def extract_docstrings(file_path):
    """
    Parses a python file and extracts docstrings.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()

    tree = ast.parse(source)
    docs = []

    # Module docstring
    module_doc = ast.get_docstring(tree)
    if module_doc:
        docs.append(f"## Module: {os.path.basename(file_path)}\n\n{module_doc}\n")

    # Classes and Functions
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            class_doc = ast.get_docstring(node)
            docs.append(f"### Class: {node.name}\n\n{class_doc if class_doc else 'No description provided.'}\n")
            
            for method in node.body:
                if isinstance(method, ast.FunctionDef):
                    method_doc = ast.get_docstring(method)
                    docs.append(f"#### Method: {method.name}\n\n{method_doc if method_doc else 'No description provided.'}\n")
        elif isinstance(node, ast.FunctionDef):
            func_doc = ast.get_docstring(node)
            docs.append(f"### Function: {node.name}\n\n{func_doc if func_doc else 'No description provided.'}\n")
            
    return "\n".join(docs)

def generate_docs():
    """
    Main function to generate the documentation.
    """
    base_dir = os.path.dirname(os.path.dirname(__file__))
    package_dir = os.path.join(base_dir, "rhalenpass")
    docs_dir = os.path.join(base_dir, "docs")
    
    os.makedirs(docs_dir, exist_ok=True)
    
    output_file = os.path.join(docs_dir, "documentation.md")
    
    files_to_parse = [
        os.path.join(package_dir, "__init__.py"),
        os.path.join(package_dir, "generator.py"),
        os.path.join(package_dir, "gui.py"),
        os.path.join(base_dir, "main.py")
    ]
    
    with open(output_file, "w", encoding="utf-8") as out:
        out.write("# RhalenPass Step-by-Step Documentation\n\n")
        out.write("This document was auto-generated from the codebase docstrings.\n\n")
        
        for file in files_to_parse:
            if os.path.exists(file):
                docs = extract_docstrings(file)
                if docs:
                    out.write(docs)
                    out.write("\n---\n\n")
                    
    print(f"Documentation successfully generated at {output_file}")

if __name__ == "__main__":
    generate_docs()
