---
title: Simulate
permalink: /features/simulate/
sidebar:
  nav: features
---

![Simulate icon](/assets/images/brand/addin-icons/Simulate.svg){: .feature-icon}
The selected setup on the whole machine, run on the controller's own engine.

## Running a program

- **Run** posts the setup and runs its program on the controller's engine in simulation - the controller's own interpreter and PLC - then plays it back: the heads, the tools, the worktable and the panel being cut.
- **Regenerate** generates the setup's toolpaths again before it posts.
- The player: to start, step back, play, step on, to end, and the timeline.

## Collisions

The tools and heads against the machine, the worktable, the jigs and the panel are checked as the run plays; each is listed with its moment. Bodies you chose as the setup's fixture in Fusion (a clamp modeled in the part) are drawn on the panel and checked too.

## The program

**ISO**, under the player: its header shows the line executing at the moment shown; opened, the lines each machining center ran so far scroll under it, each center's current line marked. A click on a line shows its moment.

## The view

**Home**, **Fit**, **Heads** and **Magazines** set the view; **?** shows the view's keys and mouse. The setup's own post settings (the ones a setup may differ in) are set here too: its next post takes them.

[All features](/features/)
