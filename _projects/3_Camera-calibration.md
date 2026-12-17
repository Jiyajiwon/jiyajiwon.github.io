---
layout: research-project
title: RGB-D Hand–Eye Calibration on PiPER
description: Adapting robot-camera calibration and visualization tools to a PiPER manipulation setup with wrist and external cameras.
permalink: /projects/hand-eye-calibration/
importance: 5
year: 2026
# eyebrow: PERCEPTION / CALIBRATION
visual: camera
mark: XYZ
img: assets/img/projects/Hand-eye-camera-calibration/Hand-eye-camera-calibration_1_edited_4-3.jpeg
highlight: Adapted an existing calibration workflow to PiPER and used geometric visualization to diagnose camera-to-robot alignment issues.
tags: [PiPER, RGB-D, ChArUco, Open3D, Hand-Eye Calibration]
---

## Aligning observation and action

For robot learning experiments, a small mismatch between a robot’s coordinate frame and a camera observation can produce large errors downstream. I adapted an existing **RAIDEN-style hand-eye calibration workflow** for a **PiPER leader–follower arm setup**, including wrist and external RGB-D cameras.

## Implementation and debugging

My work included integrating PiPER-specific joint states and forward kinematics into pose collection, recording diverse calibration poses, and inspecting the resulting transforms using **Open3D** visualizations. I used a **ChArUco board** and investigated calibration sensitivity to marker visibility, board orientation, pose diversity, and depth-camera distance.

<div class="media-frame"><img loading="lazy" src="{{ '/assets/img/projects/Hand-eye-camera-calibration/Hand-eye-camera-calibration_1_edited_4-3.jpeg' | relative_url }}" alt="Calibration setup for wrist and scene cameras" onerror="this.style.display='none';this.parentElement.classList.add('media-missing')"><div class="media-caption">01 / Calibration workspace</div></div>

## Takeaway

This work was largely **system adaptation and geometric diagnosis**, rather than proposing a new calibration method. It strengthened my ability to debug the perception stack used for real-robot manipulation experiments.
