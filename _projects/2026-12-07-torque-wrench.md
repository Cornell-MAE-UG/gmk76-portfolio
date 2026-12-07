---
title: Torque Wrench Design
description: Design of a 3/8 in drive, 600 in-lbf indicating torque wrench using hand calculations, materials selection, CAD and FEM (MAE 3270, Fall 2026)
image: /assets/images/torque_wrench_cover.png
---

<!--
HOW TO USE THIS TEMPLATE
- Match the front matter above to the format in the example project page (some templates want only the file name in "image:").
- Every image path below must match a file name in assets/images exactly (capitals and .png/.jpg too).
- Replace every line that starts with "TODO" with your own writing, then delete the TODO.
- This comment block does not show on the website. Delete it when you are done.
-->

## Overview

TODO: 2–3 sentences. What you designed (non-ratcheting 3/8 in drive indicating torque wrench rated for 600 in-lbf), the goal (at least 1 in of deflection at rated torque), the constraints (safety factors of 2 for strength, 2 for crack growth, 1.5 for fatigue), and the tools you used (Python hand calcs, Granta, Fusion, Ansys). Note who you worked with, if anyone.

**Design requirements**

| Requirement | Target |
|---|---|
| Load-point deflection at 600 in-lbf | ≥ 1.0 in |
| Strength safety factor, X<sub>o</sub> | ≥ 2.0 |
| Crack growth safety factor, X<sub>K</sub> (0.04 in crack) | ≥ 2.0 |
| Fatigue safety factor, X<sub>S</sub> (±600 in-lbf, 10<sup>5</sup> cycles) | ≥ 1.5 |

---

## 1. Baseline Design

### 1.1 Hand Calculations

The handle was modeled as a cantilever beam clamped at the drive, with the load applied at L = 16 in.

TODO: One or two sentences on the equations used (σ = Mc/I, δ = PL³/3EI, K = 1.12σ√(πa)).

```
Material: M42 Steel   L = 16.0 in, h = 0.45 in, b = 0.5 in

Stress and deflection analysis
load point deflection = 0.421 in (fails this criterion)
max normal stress = 35.56 ksi
handle force = 37.5 lbf

Safety factor results
safety factor for strength = 10.4
safety factor for crack growth = 1.06 (fails this criterion)
safety factor for fatigue = 4.22

Environmental and economic factors
weight = 1.04 lb
material cost = 6.26
Recyclable, yes
Resistance to fresh water corrosion, acceptable
machinability rating, average
sensitivity = 7.02e-04 in/(in-lbf)
```

Full script: [torque_wrench__baseline.py]({{ "/assets/code/torque_wrench__baseline.py" | relative_url }})

### 1.2 FEM Results

<img src="{{ '/assets/images/baseline_deformation.png' | relative_url }}" width="700" />

*Figure 1: Baseline directional deformation (X). TODO: check file name.*

<img src="{{ '/assets/images/baseline_normal_stress.png' | relative_url }}" width="700" />

*Figure 2: Baseline normal stress (Z). TODO: check file name.*

| Quantity | Hand calculation | FEM | Difference |
|---|---|---|---|
| Load-point deflection | 0.421 in | 0.467 in | FEM about 11% higher |
| Max normal stress | 35.6 ksi | 96.2 ksi | FEM about 2.7× higher |

### 1.3 Questions

**1. How do the FEM and hand-calculated maximum normal stresses compare? If they differ significantly, why?**

TODO: your answer.

**2. How do the FEM and hand-calculated displacements compare? If they differ, why?**

TODO: your answer.

---

## 2. My Design

### 2.1 Material Selection

TODO: Explain your approach: the material indices σ<sub>f</sub>/E (deflection) and K<sub>IC</sub>/E (fracture), which families you excluded and why, and the limits you set on price, corrosion and recyclability.

<img src="{{ '/assets/images/granta_strength_chart.png' | relative_url }}" width="600" />

*Figure 3: Granta chart of yield strength vs. Young's modulus with a selection line of slope 1. TODO: check file name.*

<img src="{{ '/assets/images/granta_toughness_chart.png' | relative_url }}" width="600" />

*Figure 4: Granta chart of fracture toughness vs. Young's modulus. TODO: check file name.*

TODO: Short comparison of your shortlisted candidates and why you chose Ti-6Al-4V (annealed). A small table works well here.

**Ti-6Al-4V (annealed) properties used**

| Property | Value |
|---|---|
| Young's modulus, E | 17.3 Msi |
| Poisson's ratio, ν | 0.37 |
| Yield strength, σ<sub>o</sub> | 132 ksi |
| Fracture toughness, K<sub>IC</sub> | 97.4 ksi√in |
| Fatigue strength (10<sup>5</sup> cycles, R = −1) | 82 ksi |
| Density | 0.161 lb/in³ |
| Price | $10.80/lb |

### 2.2 Hand Calculations

TODO: One or two sentences on how you iterated the dimensions (which requirement controlled, and how you chose L, h and b).

```
Material: Ti-6Al-4V   L = 16.0 in, h = 0.45 in, b = 0.35 in

Stress and deflection analysis
load point deflection = 1.114 in
max normal stress = 50.79 ksi
handle force = 37.5 lbf

Safety factor results
safety factor for strength = 2.6
safety factor for crack growth = 4.83
safety factor for fatigue = 1.61

Environmental and economic factors
weight = 0.41 lb
material cost = 4.38
Recyclable, yes
Resistance to fresh water corrosion, excellent
machinability rating, poor
sensitivity = 1.86e-03 in/(in-lbf)
```

Full script: [torque_wrench_handcalcs.py]({{ "/assets/code/torque_wrench_handcalcs.py" | relative_url }})

### 2.3 CAD Model

<img src="{{ '/assets/images/cad_3d.png' | relative_url }}" width="600" />

*Figure 5: 3D model of the final design. TODO: check file name.*

<img src="{{ '/assets/images/cad_drawing.png' | relative_url }}" width="700" />

*Figure 6: Dimensioned drawing of the final design. TODO: check file name.*

Downloads: [drawing (PDF)]({{ "/assets/cad/Torque_Wrench_Final_Drawing.pdf" | relative_url }}) · TODO: add links to your STEP and STL files.

### 2.4 FEM Setup: Loads and Boundary Conditions

<img src="{{ '/assets/images/load__BCs.png' | relative_url }}" width="700" />

*Figure 7: Loads and boundary conditions. (A) Zero displacement in X, Y and Z on the top 0.4 in of the drive. (B) 37.5 lbf force in X on the end face of the handle, giving 600 in-lbf at L = 16 in.*

TODO: One or two sentences on the mesh (tetrahedral, quadratic elements, element size, number of nodes and elements) and that Multizone was not used.

### 2.5 FEM Results

<img src="{{ '/assets/images/directional_def_x_updated.png' | relative_url }}" width="700" />

*Figure 8: Directional deformation in X. The load-point deflection is 1.19 in.*

<img src="{{ '/assets/images/normal_stress_REAL_1.png' | relative_url }}" width="700" />

*Figure 9: Normal stress along the handle (Z).*

<img src="{{ '/assets/images/normal_stress_REAL_max_min_2.png' | relative_url }}" width="700" />

*Figure 10: Close-up of the drive–handle corner, where the peak tension (+98.0 ksi) and compression (−98.4 ksi) occur.*

<img src="{{ '/assets/images/stress_along_path_new.png' | relative_url }}" width="700" />

*Figure 11: Normal stress (Z) along an edge of the handle. The stress peaks near the drive and falls almost linearly to zero at the load point.*

<img src="{{ '/assets/images/von_mises_plot_1.png' | relative_url }}" width="700" />

*Figure 12: Von Mises stress. The peak is at the drive–handle corner.*

**Summary of results**

| Quantity | Hand calculation | FEM |
|---|---|---|
| Load-point deflection | 1.114 in | 1.191 in |
| Sensitivity | 1.86 × 10<sup>−3</sup> in/(in-lbf) | 1.98 × 10<sup>−3</sup> in/(in-lbf) |
| Max normal stress, handle surface away from the drive | 50.8 ksi | 52.2 ksi |
| Peak normal stress at drive corner | not captured | +98.0 / −98.4 ksi |
| Peak von Mises stress at drive corner | not captured | 170.5 ksi |
| Strength safety factor, handle | 2.6 | about 2.5 |
| Strength safety factor, using peak von Mises | n/a | about 0.77 |

TODO: Discuss the results. The deflection clears 1 in in both. Why is the FEM a little higher? What is the stress concentration at the corner, why does it exceed yield locally, and how would a fillet or a wider head reduce it?

### 2.6 Verification

| Mesh | Nodes | Elements | Load-point deflection | Peak normal stress (Z) |
|---|---|---|---|---|
| Original | 3,277 | 1,113 | 1.191 in | 98.0 ksi |
| Refined | 18,958 | 5,454 | TODO | 113.9 ksi |

<img src="{{ '/assets/images/refined_mesh_stress.png' | relative_url }}" width="700" />

*Figure 13: Normal stress at the drive corner on the refined mesh.*

The reaction force at the support was −37.5 lbf in X (about 0 in Y and Z), which balances the applied 37.5 lbf load.

TODO: One or two sentences on what the refinement shows. The deflection did not change, while the corner peak kept rising, so the peak depends on the mesh.

### 2.7 Weight, Cost and Environmental Factors

| Factor | Ti-6Al-4V design | M42 baseline |
|---|---|---|
| Weight | 0.41 lb | 1.04 lb |
| Material cost | $4.38 | $6.26 |
| Recyclable | Yes | Yes |
| Fresh-water corrosion resistance | Excellent | Acceptable |
| Machinability | Poor (machining speed 38.2 sfm, from Granta) | Average |

TODO: Short discussion. It's lighter and cheaper in material than the baseline, with excellent corrosion resistance, but harder to machine. Mention the stress corrosion cracking note from Granta.

---

## 3. Reflection

**1. What other environmental, economic, safety or aesthetic factors would you consider in a design that you were going to manufacture and sell?**

TODO: your answer.

**2. What additional information, knowledge and skills would you need to acquire to fully design, cost and manufacture such a torque wrench?**

TODO: your answer.

**3. Beyond Google searching and AI queries, and if your job depended on it, how would you go about acquiring the requisite knowledge and skills, and where might you find the information you need?**

TODO: your answer.

**4. As you consider the above questions, why do you think lifelong learning is essential for engineers? How do you see yourself approaching continuous learning throughout your career?**

TODO: your answer.
