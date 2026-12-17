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

For peg-in-hole insertion on a [UR5e](https://www.universal-robots.com/products/e-series/) robot, I incorporated TCP force into the observation pipeline of an image-based [Diffusion Policy](https://github.com/real-stanford/diffusion_policy). Demonstrations were collected through [GELLO](https://github.com/wuphilipp/gello_software) teleoperation.

The policy combined **camera images, proprioceptive robot state, and TCP force observations**. While visual observations provide information about the relative positions of the peg and hole, force signals provide contact-related cues that can be difficult to infer from images alone, such as initial contact, lateral contact, and resistance during insertion.

The objective was to investigate how contact information could support learned manipulation in tasks requiring precise alignment.

<div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_lantern_third_1.8x.mp4' | relative_url }}" type="video/mp4">Your browser does not support embedded videos.</video><div class="media-caption">01 / UR5e peg-in-hole experiment</div></div>

## Policy inference and robot control

During deployment, the diffusion policy predicted **action chunks** conditioned on live visual, proprioceptive, and force observations. The predicted actions were executed through an existing **Operational Space Control (OSC)**-based torque controller on the UR5e.

In this architecture, TCP force was used as part of the policy's observation rather than as a direct force-control command. The learned policy generated manipulation actions, while OSC handled low-level motion execution on the physical robot.

## Exploratory insertion behavior

During evaluation, I observed the policy gradually rotating the wrist and probing near the hole rather than simply pushing the peg downward. The robot made incremental adjustments before attempting insertion.

<div class="video-pair"><div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_Fan_1.8x.mp4' | relative_url }}" type="video/mp4"></video><div class="media-caption">02 / Insertion view</div></div><div class="media-frame media-video"><video controls playsinline preload="metadata"><source src="{{ '/assets/video/UR_DP_Force_demo_phone_1.8x.mp4' | relative_url }}" type="video/mp4"></video><div class="media-caption">03 / Additional trial view</div></div></div>

This behavior suggests that contact observations may provide useful cues for alignment and local exploration. However, a controlled comparison with a vision-only policy would be needed to isolate the contribution of TCP force.

## Takeaway

This project highlighted the role of contact information in learned manipulation, particularly when visual observations alone may be insufficient for precise alignment. It also motivated my interest in multimodal policy learning and the interaction between learned policies and low-level robot control.
