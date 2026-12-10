---
layout: research-project
title: Contact-Rich Manipulation on UR5e
description: Exploring diffusion-policy-based peg insertion with visual, proprioceptive, and TCP force observations on a real UR5e robot.
permalink: /projects/ur5e-force-peg-in-hole/
importance: 2
year: 2026
eyebrow: MANIPULATION / CONTACT
visual: contact
mark: F
img: assets/img/projects/2_UR5e-peg-in-hole-with-diffusion-policy/UR-peg-in-hole-with-diffusion-policy_1_edited_4-3.png
highlight: Incorporated TCP force into the observation pipeline of an image-based diffusion policy and observed exploratory insertion behavior during robot deployment.
tags: [UR5e, Diffusion Policy, TCP Force, GELLO, Peg-in-Hole]
---

## Learning from contact

For peg-in-hole insertion on a **[UR5e](https://www.universal-robots.com/products/e-series/)** robot, I worked with an image-based **[Diffusion Policy](https://github.com/real-stanford/diffusion_policy)** that combined camera observations, robot state, and **TCP force signals**. Demonstrations were collected with **[GELLO teleoperation](https://github.com/wuphilipp/gello_software)**.

Force observations provided information about contact with the surface or hole—information that can be difficult to infer reliably from images alone. The aim was to study policy behavior in a contact-rich setting, not to introduce a new learning algorithm.

<div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_lantern_third_1.8x.mp4' | relative_url }}" type="video/mp4">Your browser does not support embedded videos.</video><div class="media-caption">01 / UR5e peg-in-hole experiment</div></div>

## Policy inference and deployment

During evaluation, the learned policy predicted action chunks from live observations. An existing **Operational Space Control (OSC)**-based torque-control layer executed those actions on hardware; **the OSC controller is a system component, not a claim of an algorithm I developed**.

I observed the policy gradually rotating and probing near the hole rather than driving straight down. This search-like behavior is an experimental observation; it motivates further controlled evaluation of how force inputs affect insertion performance.

<div class="video-pair"><div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_Fan_1.8x.mp4' | relative_url }}" type="video/mp4"></video><div class="media-caption">02 / Insertion view</div></div><div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_phone_1.8x.mp4' | relative_url }}" type="video/mp4"></video><div class="media-caption">03 / Additional trial view</div></div></div>

## Takeaway

Real-robot contact tasks expose the limitations of purely visual state estimation and make **observation design, control stability, and careful behavior evaluation** central to the learning pipeline.
