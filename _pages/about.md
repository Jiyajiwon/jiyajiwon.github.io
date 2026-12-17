---
layout: research-home
title: Home
permalink: /
nav: false
---

<div class="personal-research-home">
  <header class="personal-intro" aria-labelledby="personal-name">
    <div class="personal-intro-copy">
      <h1 id="personal-name">Jiwon Ryu</h1>
      <p class="personal-focus">I am an M.S. student in Computer Science at <a href="https://cims.nyu.edu/" target="_blank" rel="noopener noreferrer">NYU Courant</a>. I previously studied Intelligent Mechatronics Engineering at Sejong University, where I worked on real-robot imitation learning in the Robotics and Computer Vision Lab.</p>
      <!-- <p class="personal-context">My experience includes learning from demonstrations, contact-rich manipulation, and deploying vision-based systems on physical robots.</p> -->
      <nav class="personal-short-links" aria-label="Profile links">
        <a href="#work">Selected work</a>
        <a href="{{ '/assets/pdf/Jiwon_Ryu_CREO_20261215.pdf' | relative_url }}" target="_blank" rel="noopener noreferrer">CV</a>
        <a href="mailto:jr7443@nyu.edu">Email</a>
        <a href="https://github.com/Jiyajiwon" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://www.linkedin.com/in/jiwonryu31/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      </nav>
    </div>
  <figure class="personal-profile-photo">
    <img
      src="{{ '/assets/img/jiwonryu_profile_pic.JPG' | relative_url }}"
      alt="Jiwon Ryu"
      loading="eager"
      fetchpriority="high"
    >
  </figure>
</header>

  <section class="personal-section personal-questions" id="interests" aria-labelledby="questions-heading">
    <div class="personal-section-heading"><h2 id="questions-heading">Research interests</h2></div>
    <p>I'm interested in robot learning for manipulation, particularly how learned policies generalize beyond their training demonstrations. My previous work on imitation learning with physical robots led me to explore the limitations of learned policies in unfamiliar situations. </p>
    <p> I would like to study how robots can adapt during execution and reliably perform long-horizon manipulation tasks. I'm especially interested in world models, multimodal learning, and learning-based planning as potential approaches to these problems.</p>
  </section>

  <section class="personal-section personal-selected" id="work" aria-labelledby="work-heading">
    <div class="personal-section-heading">
      <h2 id="work-heading">Selected work</h2>
      <a class="personal-small-link" href="{{ '/projects/' | relative_url }}">All projects ↗</a>
    </div>
    <p class="personal-section-intro">A selection of experiments in manipulation, imitation learning, and robotic perception.</p>

    <article class="personal-feature" aria-labelledby="piper-heading">
      <figure class="personal-feature-media">

  <div class="personal-gif-preview">
    <a class="personal-gif-link" href="{{ '/projects/ur5e-force-peg-in-hole/' | relative_url }}" aria-label="Read about UR5e peg-in-hole experiment">
      <picture>
        <source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/img/projects/2_UR5e-peg-in-hole-with-diffusion-policy/UR-peg-in-hole-with-diffusion-policy_1_edited_4-3.png' | relative_url }}">
        <img class="personal-gif-image" src="{{ '/assets/img/previews/ur5e-peg-in-hole.gif' | relative_url }}" loading="lazy" alt="UR5e robot performing a peg-in-hole insertion task (automatically looping GIF)"
             onerror="var frame=this.closest('.personal-gif-preview');this.closest('picture').hidden=true;var vid=frame.querySelector('video');vid.hidden=false;if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches)vid.play().catch(function(){});">
      </picture>
      <video class="personal-gif-video-fallback" muted loop playsinline preload="none" hidden poster="{{ '/assets/img/projects/2_UR5e-peg-in-hole-with-diffusion-policy/UR-peg-in-hole-with-diffusion-policy_1_edited_4-3.png' | relative_url }}" aria-label="Automatically looping preview of UR5e peg-in-hole experiment">
        <source src="{{ '/assets/video/UR_DP_Force_demo_lantern_third_1.8x.mp4' | relative_url }}" type="video/mp4">
      </video>
      <span class="personal-preview-hint">View project <span aria-hidden="true">↗</span></span>
    </a>
  </div>
  <figcaption><a href="{{ '/assets/video/UR_DP_Force_demo_lantern_third_1.8x.mp4' | relative_url }}" target="_blank" rel="noopener noreferrer">Full video ↗</a></figcaption>
</figure>
      <div class="personal-feature-text">
        <p class="personal-work-type">2026</p>
        <h3 id="ur-heading"><a href="{{ '/projects/ur5e-force-peg-in-hole/' | relative_url }}">Contact-Rich Manipulation on UR5e</a></h3>
        <p>I worked with a diffusion policy using camera observations, robot state, and TCP force signals for peg-in-hole insertion. The experiments drew my attention to how contact sensing and low-level control affect learned behavior.</p>
        <a href="{{ '/projects/ur5e-force-peg-in-hole/' | relative_url }}" class="personal-read-link">Experiment notes →</a>
      </div>
    </article>

    <article class="personal-feature" aria-labelledby="nav-heading">
      <figure class="personal-feature-media">

  <div class="personal-gif-preview">
    <a class="personal-gif-link" href="{{ '/projects/piper-imitation-learning/' | relative_url }}" aria-label="Read about PiPER manipulation experiment">
      <picture>
        <source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/img/projects/1_Piper-arm-with-LeRobot/Piper_arm_with_LeRobot_vid1_1_edited.png_4-3.png' | relative_url }}">
        <img class="personal-gif-image" src="{{ '/assets/img/previews/piper-manipulation.gif' | relative_url }}" loading="lazy" alt="PiPER robot performing a long-horizon manipulation task (automatically looping GIF)"
             onerror="var frame=this.closest('.personal-gif-preview');this.closest('picture').hidden=true;var vid=frame.querySelector('video');vid.hidden=false;if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches)vid.play().catch(function(){});">
      </picture>
      <video class="personal-gif-video-fallback" muted loop playsinline preload="none" hidden poster="{{ '/assets/img/projects/1_Piper-arm-with-LeRobot/Piper_arm_with_LeRobot_vid1_1_edited.png_4-3.png' | relative_url }}" aria-label="Automatically looping preview of PiPER manipulation experiment">
        <source src="{{ '/assets/video/DP_Longhorizon__.mp4' | relative_url }}" type="video/mp4">
      </video>
      <span class="personal-preview-hint">View project <span aria-hidden="true">↗</span></span>
    </a>
  </div>
  <figcaption><span aria-hidden="true">·</span> <a href="{{ '/assets/video/DP_Longhorizon__.mp4' | relative_url }}" target="_blank" rel="noopener noreferrer">Full video ↗</a></figcaption>
</figure>
      <div class="personal-feature-text">
        <p class="personal-work-type">2026</p>
        <h3 id="piper-heading"><a href="{{ '/projects/piper-imitation-learning/' | relative_url }}">Imitation learning on PiPER</a></h3>
        <p>I collected demonstrations, trained and evaluated Diffusion Policy and VQ-BeT, and ran learned policies on physical PiPER arms. I also investigated out-of-distribution grasp failures and worked on human intervention during policy execution.</p>
        <a href="{{ '/projects/piper-imitation-learning/' | relative_url }}" class="personal-read-link">Experiment notes →</a>
      </div>
    </article>

<article class="personal-feature" aria-labelledby="so101-heading">
  <figure class="personal-feature-media">
    <div class="personal-gif-preview">
      <a class="personal-gif-link"
         href="{{ '/projects/so101-vla-generalization/' | relative_url }}"
         aria-label="Read about SO-101 VLA generalization experiments">
        <picture>
          <source media="(prefers-reduced-motion: reduce)"
                  srcset="{{ '/assets/img/projects/so101/so101_wettissue.jpg' | relative_url }}">
          <img class="personal-gif-image"
               src="{{ '/assets/img/previews/so101-vla.gif' | relative_url }}"
               loading="lazy"
               alt="SO-101 performing a wet-wipe manipulation task"
               onerror="var frame=this.closest('.personal-gif-preview');this.closest('picture').hidden=true;var vid=frame.querySelector('video');vid.hidden=false;if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches)vid.play().catch(function(){});">
        </picture>
        <video class="personal-gif-video-fallback"
               muted loop playsinline preload="none" hidden
               poster="{{ '/assets/img/projects/so101/so101_wettissue.jpg' | relative_url }}"
               aria-label="Automatically looping preview of SO-101 manipulation">
          <source src="{{ '/assets/img/projects/so101/so101_wettissue.mp4' | relative_url }}" type="video/mp4">
        </video>
        <span class="personal-preview-hint">
          View project <span aria-hidden="true">↗</span>
        </span>
      </a>
    </div>
    <figcaption><a href="{{ '/assets/img/projects/so101/so101_wettissue.mp4' | relative_url }}"
         target="_blank" rel="noopener noreferrer">Full video ↗</a>
    </figcaption>
  </figure>

  <div class="personal-feature-text">
    <p class="personal-work-type">2026</p>
    <h3 id="so101-heading">
      <a href="{{ '/projects/so101-vla-generalization/' | relative_url }}">
        VLA Robustness and Generalization on SO-101
      </a>
    </h3>
    <p>I built an SO-101 experimental testbed using LeRobot and SmolVLA and analyzed policy behavior under visual, spatial, and linguistic perturbations. I also prepared experiments and shared findings for a graduate-level robot learning workshop.</p>
    <a href="{{ '/projects/so101-vla-generalization/' | relative_url }}"
       class="personal-read-link">Experiment notes →</a>
    <span aria-hidden="true"> · </span>
    <a href="https://huggingface.co/datasets/jj-jjj/rlintern-wettissue"
       class="personal-read-link"
       target="_blank" rel="noopener noreferrer">Dataset ↗</a>
  </div>
</article>

    <article class="personal-feature" aria-labelledby="ur-heading">
      <figure class="personal-feature-media">

  <div class="personal-gif-preview">
    <a class="personal-gif-link" href="{{ '/projects/navisioner/' | relative_url }}" aria-label="Read about NAVISIONER field demonstration">
      <picture>
        <source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/img/projects/Scout-Mini-capstone-project/Scout-Mini-capstone-project_1_4-3.png' | relative_url }}">
        <img class="personal-gif-image" src="{{ '/assets/img/previews/navisioner-navigation.gif' | relative_url }}" loading="lazy" alt="NAVISIONER autonomous guide robot navigating outdoors (automatically looping GIF)"
             onerror="var frame=this.closest('.personal-gif-preview');this.closest('picture').hidden=true;var vid=frame.querySelector('video');vid.hidden=false;if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches)vid.play().catch(function(){});">
      </picture>
      <video class="personal-gif-video-fallback" muted loop playsinline preload="none" hidden poster="{{ '/assets/img/projects/Scout-Mini-capstone-project/Scout-Mini-capstone-project_1_4-3.png' | relative_url }}" aria-label="Automatically looping preview of NAVISIONER field demonstration">
        <source src="{{ 'assets/img/projects/Scout-Mini-capstone-project/navisioner_demo_video_compressed.mp4' | relative_url }}" type="video/mp4">
      </video>
      <span class="personal-preview-hint">View project <span aria-hidden="true">↗</span></span>
    </a>
  </div>
  <figcaption><a href="{{ 'assets/img/projects/Scout-Mini-capstone-project/navisioner_demo_video_compressed.mp4' | relative_url }}" target="_blank" rel="noopener noreferrer">Full video ↗</a></figcaption>
</figure>
      <div class="personal-feature-text">
        <p class="personal-work-type">2024</p>
        <h3 id="nav-heading"><a href="{{ '/projects/navisioner/' | relative_url }}">NAVISIONER — Autonomous Guide Robot</a></h3>
        <p>For my capstone, I worked on sidewalk perception and its integration with a ROS2 navigation system on Jetson AGX Orin. I improved labeling consistency and reduced on-device inference latency using TensorRT.</p>
        <a href="{{ '/projects/navisioner/' | relative_url }}" class="personal-read-link">Project details →</a>
      </div>
    </article>
    <article class="personal-feature" aria-labelledby="calibration-heading">
      <figure class="personal-feature-media">
        <div class="personal-gif-preview">
          <a class="personal-gif-link"
            href="{{ '/projects/hand-eye-calibration/' | relative_url }}"
            aria-label="Read about RGB-D hand–eye calibration">
            <img class="personal-gif-image"
                src="{{ '/assets/img/projects/Hand-eye-camera-calibration/Hand-eye-camera-calibration_1_edited_4-3.jpeg' | relative_url }}"
                loading="lazy"
                alt="RGB-D hand–eye calibration setup for PiPER">
            <span class="personal-preview-hint">
              View project <span aria-hidden="true">↗</span>
            </span>
          </a>
        </div>
        <figcaption></figcaption>
      </figure>

      <div class="personal-feature-text">
        <p class="personal-work-type">2026</p>
        <h3 id="calibration-heading">
          <a href="{{ '/projects/hand-eye-calibration/' | relative_url }}">
            RGB-D Hand–Eye Calibration on PiPER
          </a>
        </h3>
        <p>Adapted a ChArUco-based calibration pipeline to PiPER, integrating forward kinematics, RealSense RGB-D data, and Open3D to verify camera–robot alignment.</p>
        <a href="{{ '/projects/hand-eye-calibration/' | relative_url }}"
          class="personal-read-link">Project details →</a>
      </div>
    </article>

      </section>
    </div>
