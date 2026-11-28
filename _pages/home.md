---
layout: splash
title: bsFusion
permalink: /
header:
  overlay_color: "#263238"
  actions:
    - label: "Get support"
      url: "/support/"
    - label: "Terms and conditions"
      url: "/terms/"
excerpt: >-
  Your Biesse machine inside Autodesk Fusion.<br>
  <small>CAM setups in Fusion, programs your XNC controller runs - checked on the controller's own engine first.</small>
intro:
  - excerpt: >-
      **For business customers only.** bsFusion is provided as is, without warranty or liability, with no refunds.
      By buying, downloading, installing or using it you agree to the full [terms and conditions](/terms/).
      Read them before you buy. bsFusion will be available on the [Autodesk App Store](https://apps.autodesk.com/).
features_import:
  - title: "Machine import"
    excerpt: "Import a machine once, from its backup or machine folder: axes, heads, spindles, magazines and tools, as the controller keeps them."
  - title: "Machine tooling"
    excerpt: "See which tool sits in which magazine holder and on which spindle. Place, take out, mount and unmount tools where they fit."
  - title: "Worktable"
    excerpt: "Place the bars, pods and jigs the panel lies on, so every cut stays clear of them. The program sets them on the machine."
features_program:
  - title: "Tool library"
    excerpt: "Fusion's tool libraries in step with the machine: cutters, cutting data and holders, written back to the machine's data."
  - title: "Simulate"
    excerpt: "Run the program on the controller's own interpreter in simulation and watch it on the whole machine: heads, tools, worktable and panel."
  - title: "Post processing"
    excerpt: "Post from Fusion as usual. Before every post the machine, its tools and its decisions are brought up to date."
---

{% include feature_row id="intro" type="center" %}

<h2 id="features">Features</h2>

<p>bsFusion is in development; its features and how they work may change. <a href="/features/">See all features</a>.</p>

{% include feature_row id="features_import" %}

{% include feature_row id="features_program" %}

<p><a class="btn btn--primary" href="/features/">All features</a></p>

## How it works

1. **Import** your machine once.
2. **Program** a setup in Fusion's Manufacture workspace, as usual.
3. **Place** the panel's worktable.
4. **Check** the program in Simulate.
5. **Post** it, and run it on the machine after an operator's check.

Press **F1** in any bsFusion view to open its help page.

**About the machine's 3D model:** bsFusion does not yet include a complete 3D model of your machine. A correct model of your machine can be requested from [support@polosab.com](mailto:support@polosab.com).
{: .notice--info}

## Requirements

- Autodesk Fusion on Windows (64-bit).
- For the controller features (Simulate, the controller's tables): the machine vendor's software installed and licensed on the same PC. Without it, those features are switched off and the rest works.

## Independent

bsFusion is an independent product by Polos AB (polosab.com). It is not affiliated with, endorsed or supported by Biesse or Autodesk. See the [terms](/terms/) and the [privacy policy](/privacy/).
