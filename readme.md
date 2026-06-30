# T-Junction Fluid Mixer: Design & Calculation

## Project Overview
This project demonstrates the relationship between parametric 3D CAD modeling and foundational fluid dynamics. It includes a physical manifold designed in Onshape and an automated Python calculator that solves for exit velocity using the Continuity Equation.

## 1. The CAD Model
* **Software:** Onshape
* **Methodology:** Modeled using a solid-first workflow (Solid generation -> Intersection Filleting -> Uniform Shelling) to ensure aerodynamic internal fluid pathways and eliminate sharp-corner pressure drops.
* *(Insert your screenshot image here later)*

## 2. The Physics Calculator
* **Language:** Python
* **Concept:** The script applies the Continuity Equation ($A_1V_1 + A_2V_2 = A_3V_3$). It takes user inputs for pipe diameters and inlet velocities, automatically calculates the expanding cross-sectional areas, and outputs the final fluid exit velocity.