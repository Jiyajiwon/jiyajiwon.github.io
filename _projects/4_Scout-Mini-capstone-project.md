---
layout: research-project
title: NAVISIONER — Autonomous Guide Robot
description: A ROS2-based outdoor guide robot combining sidewalk perception, localization, and safe navigation for visually impaired pedestrians.
permalink: /projects/navisioner/
importance: 4
year: 2024
eyebrow: EMBODIED PERCEPTION / NAVIGATION
visual: navigation
mark: XY
img: assets/img/projects/Scout-Mini-capstone-project/Scout-Mini-capstone-project_1_4-3.png
github: https://github.com/Jiyajiwon/Navisioner
highlight: Developed the vision and ROS2 integration pipeline; improved sidewalk segmentation through data restructuring and accelerated on-device inference with TensorRT.
tags: [ROS2, Scout Mini, Jetson AGX Orin, TensorRT, Segmentation]
---

## Perception for an unstructured world

**[NAVISIONER](https://github.com/Jiyajiwon/Navisioner)** is a capstone autonomous guide robot for visually impaired pedestrians. Built on the **[Scout Mini](https://global.agilex.ai/products/scout-mini)** platform, it integrated voice commands, sidewalk recognition, obstacle detection, path tracking, and guidance within a **ROS2** architecture. I focused on the **computer vision and system integration** components.

<div class="media-frame"><img loading="lazy" src="{{ '/assets/img/projects/Scout-Mini-capstone-project/overview.png' | relative_url }}" alt="NAVISIONER guide robot and its surrounding perception system" onerror="this.style.display='none';this.parentElement.classList.add('media-missing')"><div class="media-caption">01 / NAVISIONER system overview</div></div>

## Dataset quality before model complexity

Sidewalks contain irregular boundaries, obstacles, and occlusions. I investigated inconsistent annotations in an approximately **45,000-image dataset** and reorganized class definitions around the robot's needs, improving detection performance from roughly **0.40 to 0.70+ mAP** in our project evaluation.

## From visual estimates to robot control

I implemented a sidewalk-position estimate based on segmentation boundaries and experimentally defined safety thresholds, feeding corrections into the robot's navigation behavior. I integrated the pipeline on **NVIDIA Jetson AGX Orin** and used **TensorRT INT8 quantization** to reduce inference latency from **34.97 ms to 11.96 ms** (approximately **66%**) while addressing memory limitations.

<div class="metrics-row"><div><span>mAP</span><strong>0.40 → 0.70+</strong><small>After label/class restructuring</small></div><div><span>INFERENCE LATENCY</span><strong>−65.8%</strong><small>34.97 → 11.96 ms</small></div></div>

<div class="media-frame"><img loading="lazy" src="{{ '/assets/img/projects/Scout-Mini-capstone-project/structure.png' | relative_url }}" alt="NAVISIONER ROS2 system architecture" onerror="this.style.display='none';this.parentElement.classList.add('media-missing')"><div class="media-caption">02 / ROS2 perception-to-control pipeline</div></div>

<div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/navisioner_demo_video_compressed.mp4' | relative_url }}" type="video/mp4">Your browser does not support embedded video.</video><div class="media-caption">03 / Outdoor navigation demo</div></div>

## Takeaway

The biggest lesson was that good standalone perception metrics do not automatically translate into robust robot behavior. The project pushed me toward studying **learning-based perception-to-action systems** for robots operating outside controlled environments.
