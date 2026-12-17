---
layout: research-project
title: Imitation Learning and Policy Execution on PiPER
description: Building a full demonstration-to-deployment workflow and evaluating learned manipulation policies on physical robot arms.
permalink: /projects/piper-imitation-learning/
importance: 1
year: 2026
eyebrow: ROBOT LEARNING / IMITATION
visual: robot
mark: π
img: assets/img/projects/1_Piper-arm-with-LeRobot/Piper_arm_with_LeRobot_vid1_1_edited.png_4-3.png
github: https://github.com/sejong-rcv/lerobot_piper_043
highlight: Integrated PiPER with LeRobot for demonstration collection, policy training, real-robot deployment, and investigation of manipulation failure modes.
tags: [PiPER, LeRobot, Diffusion Policy, VQ-BeT, Teleoperation]
---

## From demonstration to real-world execution

I worked with [PiPER robot arms](https://global.agilex.ai/products/piper) and [LeRobot](https://github.com/huggingface/lerobot) to build a manipulation workflow connecting **leader–follower teleoperation**, **demonstration collection**, policy training, and physical deployment. I trained and evaluated policies using **[Diffusion Policy](https://diffusion-policy.cs.columbia.edu/)** and **[VQ-BeT](https://sjlee.cc/vq-bet/)**.

<div class="media-frame">
 <img loading="lazy" src="{{ '/assets/img/projects/1_Piper-arm-with-LeRobot/piper_arm_block.png' | relative_url }}" alt="PiPER manipulation workspace for block-placement experiments" onerror="this.style.display='none';this.parentElement.classList.add('media-missing')">
 <div class="media-caption">01 / PiPER arm manipulation workspace</div>
</div>

## Probing generalization failures

In one experiment, demonstrations placed blocks randomly within a **150 mm × 150 mm training region**. I tested the resulting policy on positions outside this region. It did not successfully complete the out-of-distribution pick-and-place task in those trials. Rather than presenting these runs as successful generalization, I used them to investigate the bottleneck.

A human-in-the-loop test helped isolate the failure: when a person corrected the **pick stage** by guiding the block to the gripper, the robot could complete the remaining transport and placement. This suggested that **grasp acquisition, visual coverage, and observation mismatch** deserved closer attention than the downstream placement stage.

## Human intervention and longer-horizon tasks

I implemented intervention and resumption behavior around policy execution, working through control handoffs and leader–follower state synchronization. I also ran a sequential long-horizon placement demo involving a **banana, apple, and bell pepper**, and compared Diffusion Policy and VQ-BeT on wet-wipe stacking, observing faster VQ-BeT inference in that setup. These are task-specific observations, not claims of general superiority.

<div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/DP_Longhorizon__.mp4' | relative_url }}" type="video/mp4">Your browser does not support embedded videos.</video><div class="media-caption">02 / Long-horizon manipulation demo</div></div>

## Takeaway

This experience made the gap between offline training and physical policy execution tangible: **camera placement, action representation, latency, and control-state transitions** can be as consequential as the learned model itself.
