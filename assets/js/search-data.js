// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-home",
    title: "Home",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-projects",
          title: "Projects",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/projects/";
          },
        },{id: "nav-cv",
          title: "CV",
          description: "Academic curriculum vitae. Robot learning, robotic manipulation, research experience, and selected projects.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/cv/";
          },
        },{id: "projects-imitation-learning-and-policy-execution-on-piper",
          title: 'Imitation Learning and Policy Execution on PiPER',
          description: "Building a full demonstration-to-deployment workflow and evaluating learned manipulation policies on physical robot arms.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/piper-imitation-learning/";
            },},{id: "projects-contact-rich-manipulation-on-ur5e",
          title: 'Contact-Rich Manipulation on UR5e',
          description: "Exploring diffusion-policy-based peg insertion with visual, proprioceptive, and TCP force observations on a real UR5e robot.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/ur5e-force-peg-in-hole/";
            },},{id: "projects-camera-calibration-amp-rgb-d-alignment",
          title: 'Camera Calibration &amp;amp; RGB-D Alignment',
          description: "Adapting robot-camera calibration and visualization tools to a PiPER manipulation setup with wrist and external cameras.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/hand-eye-calibration/";
            },},{id: "projects-navisioner-autonomous-guide-robot",
          title: 'NAVISIONER — Autonomous Guide Robot',
          description: "A ROS2-based outdoor guide robot combining sidewalk perception, localization, and safe navigation for visually impaired pedestrians.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/navisioner/";
            },},{id: "projects-vla-robustness-and-generalization-on-so-101",
          title: 'VLA Robustness and Generalization on SO-101',
          description: "Evaluating how demonstration diversity and observation changes affect real-robot manipulation policies.",
          section: "Projects",handler: () => {
              window.location.href = "/projects/so101-vla-generalization/";
            },},{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];
