#!/usr/bin/env python3
"""
Bioinformatics Analysis Suite Launcher
Allows users to choose which tool to run: Phylogeny Analysis or ProVarNet
"""

import sys
import subprocess
import os
from pathlib import Path

try:
    import tkinter as tk
    from tkinter import messagebox
    HAS_TK = True
except ImportError:
    HAS_TK = False


def run_phylogeny_tool():
    """Launch the Phylogeny Analysis Tool"""
    phylogeny_path = Path(__file__).parent / "phylogeny-tool" / "main.py"
    if phylogeny_path.exists():
        subprocess.Popen([sys.executable, str(phylogeny_path)])
        if HAS_TK:
            root.destroy()
        else:
            sys.exit(0)
    else:
        error_msg = f"Phylogeny tool not found at: {phylogeny_path}"
        if HAS_TK:
            messagebox.showerror("Error", error_msg)
        else:
            print(f"ERROR: {error_msg}")


def run_provarnet():
    """Launch ProVarNet"""
    provarnet_path = Path(__file__).parent / "provarnet" / "app.py"
    if provarnet_path.exists():
        subprocess.Popen([sys.executable, str(provarnet_path)])
        if HAS_TK:
            root.destroy()
        else:
            sys.exit(0)
    else:
        error_msg = f"ProVarNet not found at: {provarnet_path}"
        if HAS_TK:
            messagebox.showerror("Error", error_msg)
        else:
            print(f"ERROR: {error_msg}")


def create_gui():
    """Create simple GUI launcher"""
    global root
    root = tk.Tk()
    root.title("Bioinformatics Analysis Suite")
    root.geometry("450x300")
    root.resizable(False, False)
    
    # Title
    title_label = tk.Label(
        root, 
        text="🧬 Bioinformatics Analysis Suite",
        font=("Arial", 16, "bold"),
        pady=20
    )
    title_label.pack()
    
    # Description
    desc_label = tk.Label(
        root,
        text="Choose which tool to launch:",
        font=("Arial", 11),
        pady=10
    )
    desc_label.pack()
    
    # Button frame
    button_frame = tk.Frame(root)
    button_frame.pack(pady=20)
    
    # Phylogeny button
    phylo_btn = tk.Button(
        button_frame,
        text="Phylogeny Analysis Tool",
        command=run_phylogeny_tool,
        width=25,
        height=2,
        font=("Arial", 10),
        bg="#4CAF50",
        fg="white",
        cursor="hand2"
    )
    phylo_btn.pack(pady=10)
    
    # Description for phylogeny
    phylo_desc = tk.Label(
        button_frame,
        text="NCBI sequences, MUSCLE alignment, phylogenetic trees",
        font=("Arial", 9),
        fg="gray"
    )
    phylo_desc.pack()
    
    # ProVarNet button
    provar_btn = tk.Button(
        button_frame,
        text="ProVarNet",
        command=run_provarnet,
        width=25,
        height=2,
        font=("Arial", 10),
        bg="#2196F3",
        fg="white",
        cursor="hand2"
    )
    provar_btn.pack(pady=10)
    
    # Description for ProVarNet
    provar_desc = tk.Label(
        button_frame,
        text="Protein structure, variants, disease associations, networks",
        font=("Arial", 9),
        fg="gray"
    )
    provar_desc.pack()
    
    root.mainloop()


def console_launcher():
    """Simple console-based launcher if tkinter is not available"""
    print("\n" + "="*50)
    print("🧬 Bioinformatics Analysis Suite")
    print("="*50)
    print("\nChoose which tool to launch:")
    print("\n1. Phylogeny Analysis Tool")
    print("   - NCBI sequences, MUSCLE alignment, phylogenetic trees")
    print("\n2. ProVarNet")
    print("   - Protein structure, variants, disease associations, networks")
    print("\n0. Exit")
    print("\n" + "="*50)
    
    while True:
        choice = input("\nEnter your choice (1, 2, or 0): ").strip()
        
        if choice == "1":
            run_phylogeny_tool()
            break
        elif choice == "2":
            run_provarnet()
            break
        elif choice == "0":
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, or 0.")


if __name__ == "__main__":
    if HAS_TK:
        create_gui()
    else:
        console_launcher()
