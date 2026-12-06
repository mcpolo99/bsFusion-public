---
title: Tool library
permalink: /features/tool-library/
sidebar:
  nav: features
---

![Tool library icon](/assets/images/brand/addin-icons/ToolLibrary.svg){: .feature-icon}
Fusion's tool libraries, edited here: each tool's general data, cutter, cutting data and post processor data.

## A machine's library

A machine's tools are the controller's: their library follows it.

- Speeds (descent, advance, rotation and their limits, a drill's piercing) are written to the controller when it keeps them, else kept with the machine.
- **+ New** and **Duplicate** make the tool on the machine too, from one of its tools of the same kind and fitting. A tool added in Fusion's own Tool Library reaches the machine the same way at the next post.
- **Delete** is done on the machine, in [Machine tooling](/features/machine-tooling/).
- The **Machine** tab chooses the tool's holder from the holder library.
- **Shape from sketch** (Machine tab) reads the tool's shape drawn in Fusion - holder and tool as mounted - and draws the tool from it here and in Simulate.

## Tool holders

The holder library (HSK F63 cones and the like), shared by every machine: each holder's connection, gauge length and outline. The cones of the machine's parts library are imported with each machine; a holder you edit or add is your own, and an import keeps it.

**From sketch** reads a holder you draw in Fusion: a sketch with a centerline (the axis), a construction line across it at the spindle face (the gauge line) and the half outline beside the axis, the tool side at the bottom. Select the sketch and press **From sketch**: the holder is added under the sketch's name; drawn again, it is replaced.

## The view

The selected tool is drawn to scale: its holder, shank and cutting part. **Front** and **Fit** set the view. **Read again** reads the library from Fusion, **Revert** drops the unsaved changes.

[All features](/features/)
