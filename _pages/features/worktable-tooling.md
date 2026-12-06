---
title: Worktable tooling
permalink: /features/worktable-tooling/
sidebar:
  nav: features
---

![Worktable tooling icon](/assets/images/brand/addin-icons/WorktableTooling.svg){: .feature-icon}
Place the worktable of the selected setup: where the bars and pods stand and which jigs (vacuum cups, clamps) sit on them, so the panel lies safely and every cut stays clear of them. The program sets the worktable on the machine; Simulate shows it as the setup's fixture.

{% include figure popup=true image_path="/assets/images/features/worktable-tooling.webp" alt="Worktable tooling: the bars and pods placed under the panel, with the supports catalog" caption="Worktable tooling: pods placed under the panel, picked from the machine's supports. Click to enlarge." %}

## Placing the panel and the table

- **Origins**: the executions the panel is placed on - each origin and the corner it is held by. The first is the active one.
- **Move, rotation, mirror**: an execution's code moved in X / Y / Z, turned about Z / X / Y and mirrored in X / Y, about the panel's middle. Executions with the same transform share one block of the program.
- **Pods and jigs**: drag a jig from the library onto a pod, or **All pods** to put it on every pod; turn it, align pods **To first**, to the **Lowest** or **Highest**, or evenly.
- **Auto place**: places the pods and cups by itself, clear of the cuts - the piece's through cuts and every cut its toolpaths take below the stock, each as wide as its tool. Its rules are saved per machine. On a flat table (a spoilboard) there is nothing to place.
- **Drawn pose** shows the table as drawn, **Clear** removes the placement.

## The view

**Home**, **Table** and **Fit** set the view. Press **?** for the view's keys and mouse.

[All features](/features/)
