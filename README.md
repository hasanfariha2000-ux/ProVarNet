# 🧬 Bioinformatics Analysis Suite

A comprehensive suite of bioinformatics tools combining **phylogenetic analysis** and **protein variant/network analysis** capabilities.

## 📦 Included Tools

This repository contains two powerful bioinformatics applications:

### 1. **Phylogeny Analysis Tool** (`phylogeny-tool/`)

A Python application to automate the retrieval of biological sequences from NCBI, align them using MUSCLE, and generate phylogenetic trees with genetic divergence analysis.

#### Features
* **Automated Download:** Fetches protein sequences from NCBI using accession numbers
* **Data Cleaning:** Automatically removes duplicate species and formats names
* **Sequence Alignment:** Uses **MUSCLE** algorithm (included)
* **Analysis:** Calculates genetic divergence percentages matrix
* **Visualization:** 
  * Draws Phylogenetic Trees (Neighbor Joining)
  * Displays Clustal format alignment text
* **User Interface:** Full graphical interface using Tkinter (no code required)

#### How to Use
1. **Configuration:**
   * Enter your email (required by NCBI)
   * Select your CSV Data file
   * Select the `muscle.exe` file path
   * Click **LOAD**
2. **Execution:**
   * Select a Reference Species for comparison
   * Click **RUN ANALYSIS**
3. **Results:**
   * Select species in the table (Ctrl + Click)
   * Click **DRAW TREE** to see the graph

#### Running
```bash
cd phylogeny-tool
python main.py
```

---

### 2. **ProVarNet** (`provarnet/`)

Protein Structure, Variant & Network Analysis Tool - A PyQt5-based desktop application for exploring protein structure, sequence variants, disease associations, and protein–protein interaction networks using a single UniProt ID as input.

#### Features
* **Protein Summary Retrieval:** Fetches and displays protein metadata from UniProt
* **AlphaFold Structure Viewer:** Interactive 3D visualization of protein structures using py3Dmol
* **Protein–Protein Interaction Network:** Visualizes interaction networks as plots
* **Variant Analysis:** Graphical analysis of protein variants with summary panels
* **Disease-associated Variant Analysis:** 
  * Summarize disease associations and visualize variant distributions
  * Displays disease-linked variants in a sortable, filterable table
  * Column-wise filtering

#### Input
The application accepts a UniProt protein ID (e.g., P04637, P38398, Q9Y6K9) as input.

#### UI Overview
- **Welcome Page:** Input UniProt ID and fetch protein summary
- **Menu Page:** Navigate to AlphaFold Structure, Protein–Protein Interactions, Variant Analysis, Disease Association
- **Dialog Windows:** Dedicated windows for each analysis module

#### Running
```bash
cd provarnet
python app.py
```

---

## 🚀 Quick Start (Launcher)

For easy access to both tools, use the **launcher**:

```bash
python launcher.py
```

The launcher provides a simple GUI to choose which tool to run. If tkinter is not available, it will fall back to a console menu.

---

## 🚀 Installation

### Prerequisites
* Python 3.x
* Internet connection for API-based data retrieval

### Setup
1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd BioAnalysis-Suite
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the launcher (recommended)**
   ```bash
   python launcher.py
   ```

   **Or run tools directly:**
   * For phylogenetic analysis:
     ```bash
     cd phylogeny-tool
     python main.py
     ```
   * For protein variant/network analysis:
     ```bash
     cd provarnet
     python app.py
     ```

## ⚠️ Notes

* **Phylogeny Tool:** Requires NCBI email registration and `muscle.exe` for alignment
* **ProVarNet:** Requires internet connection; some proteins may not have variant or disease data available
* Large proteins may take longer to visualize
