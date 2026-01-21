#!/usr/bin/env python3
import ast
import os
import sys
import json
from typing import Any, Dict, List, Optional, Tuple
import argparse

def literal_or_repr(node: ast.AST, source: Optional[str] = None) -> Any:
    """Return Python literal if possible; else a readable expression string."""
    try:
        return ast.literal_eval(node)
    except Exception:
        return ast.unparse(node)

def callee_name(node: ast.AST) -> Optional[str]:
    """Return the function name if node is a simple name or attribute ending with add_send_format."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr  # the attribute part (e.g., obj.add_send_format -> 'add_send_format')
    return None

class AddPackageFinder(ast.NodeVisitor):
    def __init__(self, source: str):
        self.results: List[Dict[str, Any]] = []
        self.source = source

    def visit_Call(self, node: ast.Call):
        name = callee_name(node.func)
        if name == "add_send_format" or name == "add_recv_format":
            # Map positional args into param names: add_send_format(name, type)
            pos = list(node.args)
            kw: Dict[str, ast.AST] = {k.arg: k.value for k in node.keywords if k.arg is not None}

            name_arg = None
            path_arg = None
            type_arg = None

            if pos:
                name_arg = pos[0]
            if len(pos) > 1:
                path_arg = pos[1]
            if len(pos) > 2:
                type_arg = pos[2]

            if "name" in kw:
                name_arg = kw["name"]
            if "path" in kw:
                path_arg = kw["path"]
            if "type" in kw:
                type_arg = kw["type"]

            self.results.append({
                "lineno": node.lineno,
                "col": node.col_offset,
                "func": name,
                "name": literal_or_repr(name_arg, self.source) if name_arg is not None else None,
                "path": literal_or_repr(path_arg, self.source) if path_arg is not None else None,
                "type": literal_or_repr(type_arg, self.source) if type_arg is not None else None,
            })
        # Keep walking
        self.generic_visit(node)

def analyze_path(path: str) -> List[Dict[str, Any]]:
    """Walk a file or directory and collect add_send_format(name, type) calls."""
    collected: List[Dict[str, Any]] = []

    def handle_file(fp: str):
        try:
            with open(fp, "r", encoding="utf-8") as f:
                src = f.read()
            tree = ast.parse(src, filename=fp)
            finder = AddPackageFinder(src)
            finder.visit(tree)
            for item in finder.results:
                collected.append({"file": fp, **item})
        except (SyntaxError, UnicodeDecodeError) as e:
            # Skip files that aren't valid Python or unreadable
            collected.append({"file": fp, "error": str(e)})

    if os.path.isdir(path):
        for root, _, files in os.walk(path):
            for fn in files:
                if fn.endswith(".py"):
                    handle_file(os.path.join(root, fn))
    else:
        handle_file(path)

    return collected

def generate_dpu_file(results: List[Dict[str, Any]], output_path: str) -> None:
    SOCKET_IP = "127.0.0.1"
    SOCKET_PORTSEND = 8081
    SOCKET_PORTRECEIVE = 8081
    BIG_ENDIAN = "true"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("DPUSocket Socket {\n")
        f.write("\tComputer = {ASS};\n")
        f.write("\tIndex = 200;\n")
        f.write("\tFamily = \"HSTrier\";\n")
        f.write("\tTreeviewGroup = \"HSTrier\";\n\n")
        f.write("\tSocket_IsTCPIP = true;\n")
        f.write("\tSocket_IsServer = true;\n")
        f.write(f"\tSocket_IP = \"{SOCKET_IP}\";\n")
        f.write(f"\tSOCKET_PortSend = \"{SOCKET_PORTSEND}\";\n")
        f.write(f"\tSocket_PortReceive = \"{SOCKET_PORTRECEIVE}\";\n")
        f.write(f"\tBigEndian = {BIG_ENDIAN};\n\n")
        
        send_def = ()
        for result in results:
            if result["func"] == "add_recv_format":
                send_def = (*send_def, (result["name"], result["type"]))

        send_def = tuple(sorted(send_def, key=lambda x: x[0]))
        send_def = send_def.__str__()
        send_def = send_def.replace("'", "")
        send_def = send_def.replace("),)", "))")

        f.write(f"\tSendDefinition = { send_def };\n")

        recv_def = ()
        for result in results:
            if result["func"] == "add_send_format":
                recv_def = (*recv_def, (result["name"], result["type"]))

        recv_def = tuple(sorted(recv_def, key=lambda x: x[0]))
        recv_def = recv_def.__str__()
        recv_def = recv_def.replace("'", "")
        recv_def = recv_def.replace("),)", "))")

        f.write(f"\tReceiveDefinition = { recv_def };\n")
        f.write("};\n\n")

        f.write("Connections = {\n")

        connections = ""
        for result in results:
            if result["func"] == "add_send_format":
                connections += f"\tSocket.{result['name']}"
                connections += " -> "
                connections += f"{result['path']},\n"

        for result in results:
            if result["func"] == "add_recv_format":
                connections += f"\t{result['path']}"
                connections += " -> "
                connections += f"Socket.{result['name']},\n"
        
        connections = connections.rstrip(",\n") + "\n"
        f.write(connections)
        f.write("};\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generates a SILAB DPU Description for the Socket connection.")
    parser.add_argument("path", help="Path to a Python file or directory to analyze.")
    args = parser.parse_args()
    
    results = analyze_path(args.path)

    # print(json.dumps(results, indent=2, ensure_ascii=False))

    generate_dpu_file(results, "generated_dpu.inc")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())