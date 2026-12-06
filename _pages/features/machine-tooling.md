---
title: Machine tooling
permalink: /features/machine-tooling/
sidebar:
  nav: features
---

![Machine tooling icon](/assets/images/brand/addin-icons/MachineTooling.svg){: .feature-icon}
The magazines' holders and the spindles with their tools, as the controller keeps them.

## Placing and mounting tools

- **Place** a tool into an empty holder, **take out** a holder's tool, **mount** a tool on an empty spindle, **unmount** it. A tool fits only where its fitting allows: a cone tool in a router head's spindle or its magazine, a drill-head drill on a drill head's spindle.
- **New tool** makes a tool for the controller from one of its own tools (its template), with your name, sizes and speeds.
- Your changes are kept as a draft until **Save** writes them to the controller (its running database when it runs the machine, else its data files). **Refresh** reads the controller again and drops the draft.

## Kept in step

Every saved change reaches Fusion's tool library and machine at once. A change made on the controller itself (a length or diameter correction, a tool added or removed) reaches them too while the controller runs the open document's machine: the add-in looks every 15 seconds, and the document's operations take the changed tools.

## The view

**Home**, **Magazines**, **Spindles** and **Fit** set the view.

[All features](/features/)
