# 🏗️ Truss Topology Optimization using FEM, Genetic Algorithm & PSO

## 📌 Overview

This project implements a **structural optimization framework for 2D truss systems** using:

* Finite Element Method (FEM) for structural analysis
* Genetic Algorithm (GA) for topology optimization
* Particle Swarm Optimization (PSO) for cross-sectional sizing

The goal is to **minimize structural weight while satisfying stress, buckling, and displacement constraints**.

---

## 🎯 Problem Definition

We consider a planar truss structure defined by a set of nodes and possible connectivity edges.

### Objective:

Minimize total structural weight:

$$
W = \sum_{e=1}^{N} \rho \cdot A_e \cdot L_e
$$

Where:

* ρ: material density
* Aₑ: cross-sectional area
* Lₑ: element length

---

### Constraints:

* Maximum nodal displacement limit
* Yield stress constraint
* Euler buckling constraint
* Connectivity constraint (no disconnected structure)

---

## 🧠 Methods

### 1. Finite Element Analysis (FEM)

* 2D truss element formulation
* Global stiffness matrix assembly
* Linear static analysis
* Computation of:

  * Displacements
  * Axial forces
  * Element stresses

---

### 2. Genetic Algorithm (Topology Optimization)

GA is used to optimize the **truss connectivity (which members exist)**.

* Chromosome = subset of candidate edges
* Fitness function:

  * Structural weight
  * Penalty for constraint violations

---

### 3. Particle Swarm Optimization (Sizing Optimization)

PSO optimizes **cross-sectional diameters of selected truss members**.

* Each particle = vector of diameters
* Objective = weight + constraint penalties

---

## 📊 Workflow

```
Nodes → Delaunay Triangulation → Candidate Links
        ↓
   Genetic Algorithm (Topology Optimization)
        ↓
   Best Truss Structure
        ↓
   PSO (Size Optimization)
        ↓
   Final Optimized Design
```

---

## 📁 Project Structure

```
truss-optimization/
│
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   └── nodes_coordinates.csv
│
├── src/
│   ├── config.py
│   ├── fem_solver.py
│   ├── truss_model.py
│   ├── genetic_algorithm.py
│   ├── particle_swarm.py
│   └── visualization.py
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/truss-optimization.git
cd truss-optimization
pip install -r requirements.txt
```

---

## 🚀 How to Run

### 1. Run full optimization pipeline:

```bash
python main.py
```

---

## 📈 Output

The project provides:

* Convergence plot (GA)
* Structural weight evolution
* Constraint violation history
* Final optimized truss configuration
* PSO convergence results

---

## 🧪 Key Features

* ✔ Finite Element Method (2D truss solver)
* ✔ Genetic Algorithm for topology design
* ✔ Particle Swarm Optimization for sizing
* ✔ Stress + buckling constraints
* ✔ Modular and extensible architecture
* ✔ Real engineering structural formulation

---

## 🧠 Engineering Concepts Used

* Structural Mechanics
* Linear Elasticity
* Euler Buckling Theory
* Optimization Algorithms
* Numerical Linear Algebra
* Graph-based topology generation (Delaunay triangulation)

---

## 📊 Example Results

After optimization, the system outputs:

* Minimum weight structure
* Maximum displacement at critical node
* Maximum stress utilization
* Buckling safety factor

---

## 📌 Future Improvements

* 3D truss extension
* Nonlinear FEM
* Multi-objective optimization (Pareto front)
* Constraint-adaptive GA
* GPU acceleration for FEM solver
* GUI for interactive visualization

---

## 🧑‍💻 Author

Pouya M
Engineering Optimization & Computational Mechanics

---

## 📄 License

This project is released for educational and research purposes.

---

## ⭐ If you like this project

Give it a star on GitHub — it helps showcase the work in your portfolio.
