---
layout: research-home
title: Projects
permalink: /projects/
nav: true
nav_order: 1
---

<div class="research-listing">
  <header class="listing-lead">
    <h1>Projects</h1>
    <p>A selection of experiments in manipulation, imitation learning, and robotic perception.</p>
  </header>
  <div class="research-project-grid">
    {% assign sorted_projects = site.projects | sort: 'importance' %}
    {% for project in sorted_projects %}
      {% include research_project_card.liquid %}
    {% endfor %}
  </div>
</div>
