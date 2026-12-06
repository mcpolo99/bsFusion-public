---
title: Features
permalink: /features/
toc: true
toc_label: Features
toc_sticky: true
classes: wide
---

bsFusion brings your woodworking CNC machine into Autodesk Fusion's Manufacture workspace. It is made for Biesse machines running the XNC controller: it imports the machine, keeps your tools in step with it, places the worktable, checks the program on the controller's own engine, and posts programs the controller runs.

**In development.** bsFusion is being developed, and its features and how they work may change. What is described here is the direction of the product, not a fixed specification or a promise; the current build is what decides what it does.
{: .notice--warning}

## Where to find it

bsFusion adds its own BSFUSION group to the toolbar of Fusion's Manufacture workspace:

| | Command | What it opens |
|---|---|---|
| ![Machine tooling](/assets/images/brand/addin-icons/MachineTooling.svg){: .feature-icon} | [Machine tooling](/features/machine-tooling/) | The magazines, spindles and tools, as the controller keeps them |
| ![Tool library](/assets/images/brand/addin-icons/ToolLibrary.svg){: .feature-icon} | [Tool library](/features/tool-library/) | Fusion's tool libraries, kept in step with the machine |
| ![Worktable tooling](/assets/images/brand/addin-icons/WorktableTooling.svg){: .feature-icon} | [Worktable tooling](/features/worktable-tooling/) | The bars, pods and jigs your panel lies on |
| ![Simulate (XNC)](/assets/images/brand/addin-icons/Simulate.svg){: .feature-icon} | [Simulate (XNC)](/features/simulate/) | The program run on the controller's own engine |
| ![Settings](/assets/images/brand/addin-icons/Settings.svg){: .feature-icon} | [Settings](/features/settings/) | Your machines, the machine mode, the controller engine, the post's settings |
| ![Report a problem](/assets/images/brand/addin-icons/Report.svg){: .feature-icon} | [Report a problem](/features/report-a-problem/) | A zip with what support needs to troubleshoot, saved where you choose |

{% include figure popup=true image_path="/assets/images/features/bsfusion-toolbar.webp" alt="The BSFUSION group in Fusion's Manufacture toolbar" caption="The BSFUSION group in the Manufacture toolbar." %}

The same commands are under Utilities > Add-ins > bsFusion.

{% include figure popup=true image_path="/assets/images/features/addins-menu.webp" alt="The bsFusion menu under Utilities, Add-ins" caption="The bsFusion menu under Utilities > Add-ins." %}

## Machine import

Import your machine once, from a machine backup or its machine folder. bsFusion reads the machine as the controller keeps it - its axes, heads, spindles and aggregates, magazines and tools, and its configuration - and sets it up in Fusion. Where a machine part has no 3D shape of its own, bsFusion fills it from the shapes it ships with; a part it cannot show is listed, so nothing is silently missing.

## Machine tooling

![Machine tooling icon](/assets/images/brand/addin-icons/MachineTooling.svg){: .feature-icon}
See which tool sits in which magazine holder and on which spindle, as the controller keeps it, and change it: place a tool in a holder, take one out, mount a tool on a spindle, unmount it - each only where it fits. Make a new tool from one of the controller's own tool templates, with your name, sizes and speeds. Your changes reach Fusion's tool library, and - where it applies - the controller's own tool data. Changes made on the controller are picked up too. [More about Machine tooling](/features/machine-tooling/).

## Worktable

![Worktable icon](/assets/images/brand/addin-icons/WorktableTooling.svg){: .feature-icon}
Place the worktable your panel lies on: the bars and pods, and the jigs (vacuum cups, clamps) on them, so the panel is held safely and every cut stays clear. Set where the panel sits and how its program is laid out - moved, turned or mirrored across the table. An auto-place can set the pods and cups for you, clear of the cuts. The placed worktable goes into the program and is shown in the simulation. [More about Worktable tooling](/features/worktable-tooling/).

{% include figure popup=true image_path="/assets/images/features/worktable-tooling.webp" alt="Worktable tooling: the bars and pods placed under the panel, with the supports catalog" caption="Worktable tooling: pods placed under the panel, picked from the machine's supports." %}

## Tool library

![Tool library icon](/assets/images/brand/addin-icons/ToolLibrary.svg){: .feature-icon}
Keep Fusion's tool libraries in step with the machine: each tool's cutter, cutting data and holder, and the machine's own speeds, kept together so a change in one place carries to the other. Manage the tool holders the tools sit in. A tool's real shape can be drawn in Fusion and read back, so what you program and what you simulate match the tool on the machine. [More about Tool library](/features/tool-library/).

## Simulate

![Simulate icon](/assets/images/brand/addin-icons/Simulate.svg){: .feature-icon}
Run a setup's program on the controller's own engine in simulation - its real interpreter, not an approximation - and play it back on the whole machine: the heads, the tools, the worktable and the panel being cut. Collisions between the tools, heads, machine, worktable, jigs and panel are checked as it plays, each listed with the moment it happens. The program's lines are shown as they run, so you can follow the machine against its code. [More about Simulate](/features/simulate/).

## Post processing

Post from Fusion as you normally would. Before every post, bsFusion brings the machine, its tools and its decisions up to date, so the program is one the machine can actually run. Post settings are shared where they are the same across machines, and kept per machine where they differ.

## Machine data

![Machine data icon](/assets/images/brand/addin-icons/MachineData.svg){: .feature-icon}
Read the controller's own tables, as the controller keeps them, without leaving Fusion - a read-only look at the machine's data when you need to check it. [More about Machine data](/features/machine-data/).

## What you need

- Autodesk Fusion on Windows (64-bit).
- For the controller features (Simulate and the machine data): the machine vendor's software installed and licensed on the same computer. Without it, those features are switched off and the rest still works.

bsFusion does not yet include a complete 3D model of every machine; a correct model of your machine can be requested from [support@polosab.com](mailto:support@polosab.com).

Questions about a feature, or something you wish it did? [Ask or suggest it](/support/).
