---
title: Settings
permalink: /features/settings/
sidebar:
  nav: features
---

![Settings icon](/assets/images/brand/addin-icons/Settings.svg){: .feature-icon}
The add-in's settings and data: your machines, how the add-in runs, the controller's engine and the post's settings.

## Machines

Every machine the add-in knows, one row each: its machine folder, whether it is imported, its model, its tools, whether its 3D model is built, and the post it posts with.

- **Run in XNC** makes the controller's engine run this machine (virtual mode only): the engine is stopped, its folders swapped and started again.
- **Machine folder ...** chooses the machine's controller folder.
- **Import tools** imports its tools and configuration: Fusion's tool library and machine for it.
- **Build model** builds its 3D model and kinematics from its machine model export, for Simulate.
- **Post**: the post the machine posts with.
- **Remove** removes the machine from the add-in's data; its controller folder stays.

**Import backup ...** imports a machine from a machine backup (`.bBack`): a preview first, then **Import**. Not every backup holds its parts' drawings and meshes: a part it lacks them for gets them from the 3D library the add-in is installed with; a part found in neither is named in the preview. Every import also adds the 3D library's jigs, clamps, supports and cones your library does not have yet.

## Machine mode

Virtual (this computer runs the controller in simulation) or installed on the machine (posting is held to the live machine's tooling).

## Controller engine

The controller engine's state, with **Start**, **Stop** and **Restart**.

## Post processing

The post's own settings, alike for every machine (the optimizer, the program's parameters), and each machine's own (its heads, feeds and speeds). A change is written into every machine's Fusion machine at once, and every document's setups take it at their next post.

[All features](/features/)
