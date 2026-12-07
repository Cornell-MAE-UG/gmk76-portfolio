#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 15:05:47 2026

@author: gracekrotine
"""

import math
# inputs
name = "Ti-6Al-4V"         # material name
M = 600.0                   # in-lbf
L = 16.0                    # in
h = 0.45                    # in
b = 0.35                     # in
E = 17.3e6               # Young's modulus (psi)
nu = 0.37                   # Poisson's ratio
su = 132e3               # yield strength (psi)
KIC = 97.4e3               # fracture toughness (psi*sqrt(in))
sfatigue = 82e3         # fatigue strength, 10^5 cycles, R = -1 (psi)
rho = 0.161                 # density (lb/in^3)
cost = 10.8                # dollars per pound
recyclable = "yes"
fresh_water_resistance = "excellent"
machinability = "poor"

# requirements
a = 0.04                    # in
Y = 1.12                    # geometry factor
min_deflection = 1.0        # in
X_o = 2.0                   # safety factor, yield / brittle failure
X_K = 2.0                   # safety factor, crack growth
X_S = 1.5                   # safety factor, fatigue

# stress & deflection
P = M / L                               # force at the handle (lbf)
I = b * h**3 / 12                       # moment of inertia (in^4)
c = h / 2                               # (in)
sigma = M * c / I                       # max bending stress (psi)
delta = P * L**3 / (3 * E * I)          # tip deflection (in)

# safety factors
SF_strength = su / sigma
K_I = Y * sigma * math.sqrt(math.pi * a)  # stress intensity factor
SF_crack = KIC / K_I
SF_fatigue = sfatigue / sigma

# weight & cost
weight = rho * h * b * L                 # lb
material_cost = weight * cost            # $


def check(passes):
    return "" if passes else " (fails this criterion)"

# sensitivity
sensitivity = delta / M   # in / in-lbf


# output
print(f"Material: {name}   L = {L} in, h = {h} in, b = {b} in\n")
print("Stress and deflection analysis")
print(f"load point deflection = "
      f"{delta:.3f} in{check(delta >= min_deflection)}")
print(f"max normal stress = {sigma / 1e3:.2f} ksi")
print(f"handle force = {P:.1f} lbf\n")

print("Safety factor results")
print(f"safety factor for strength =" 
      f" {SF_strength:.1f}{check(SF_strength >= X_o)}")
print(f"safety factor for crack growth ="
      f" {SF_crack:.2f}{check(SF_crack >= X_K)}")
print(f"safety factor for fatigue = "
      f"{SF_fatigue:.2f}{check(SF_fatigue >= X_S)}\n")

print("Environmental and economic factors")
print(f"weight = {weight:.2f} lb")
print(f"material cost = ${material_cost:.2f}")
print(f"Recyclable, {recyclable}")
print(f"Resistance to fresh water corrosion, {fresh_water_resistance}")
print(f"machinability rating, {machinability}")

print(f"sensitivity = {sensitivity:.2e} in/(in-lbf)")
