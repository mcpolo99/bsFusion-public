---
title: Features
permalink: /features/
sidebar:
  nav: features
---

bsFusion brings your woodworking CNC machine into Autodesk Fusion's Manufacture workspace. It is made for Biesse machines running the XNC controller: it imports the machine, keeps your tools in step with it, places the worktable, checks the program on the controller's own engine, and posts programs the controller runs.

**In development.** bsFusion is being developed, and its features and how they work may change. What is described here is the direction of the product, not a fixed specification or a promise; the current build is what decides what it does.
{: .notice--warning}

| | Feature | What it is for |
|---|---|---|
| [![Settings](/assets/images/brand/addin-icons/Settings.svg){: .feature-icon}](/features/settings/) | [Settings](/features/settings/) | Your machines, importing a machine, the machine mode, the controller engine and the post's settings |
| [![Machine tooling](/assets/images/brand/addin-icons/MachineTooling.svg){: .feature-icon}](/features/machine-tooling/) | [Machine tooling](/features/machine-tooling/) | Which tool is in which magazine holder and on which spindle, as the controller keeps it |
| [![Worktable tooling](/assets/images/brand/addin-icons/WorktableTooling.svg){: .feature-icon}](/features/worktable-tooling/) | [Worktable tooling](/features/worktable-tooling/) | The bars, pods and jigs the panel lies on, placed clear of the cuts |
| [![Tool library](/assets/images/brand/addin-icons/ToolLibrary.svg){: .feature-icon}](/features/tool-library/) | [Tool library](/features/tool-library/) | Fusion's tool libraries, the machine's tool speeds and the tool holders |
| [![Simulate](/assets/images/brand/addin-icons/Simulate.svg){: .feature-icon}](/features/simulate/) | [Simulate](/features/simulate/) | The setup's program run on the controller's own engine, played back on the whole machine |
| [![Machine data](/assets/images/brand/addin-icons/MachineData.svg){: .feature-icon}](/features/machine-data/) | [Machine data](/features/machine-data/) | The controller's tables as it keeps them, read-only |
| [![Report a problem](/assets/images/brand/addin-icons/Report.svg){: .feature-icon}](/features/report-a-problem/) | [Report a problem](/features/report-a-problem/) | A zip with what support needs to troubleshoot, saved where you choose |

Posting stays as you know it: post from Fusion, and before every post bsFusion brings the machine, its tools and its decisions up to date.

The commands are in the BSFUSION group of the Manufacture toolbar and under Utilities > Add-ins > bsFusion: [where to find them](/features/where-to-find-it/).

## What you need

- Autodesk Fusion on Windows (64-bit).
- For the controller features (Simulate and the machine data): the machine vendor's software installed and licensed on the same computer. Without it, those features are switched off and the rest still works.

bsFusion does not yet include a complete 3D model of every machine; a correct model of your machine can be requested from [support@polosab.com](mailto:support@polosab.com).

Questions about a feature, or something you wish it did? [Ask or suggest it](/support/).
