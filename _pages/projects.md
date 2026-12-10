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
    <p>Selected work from robot learning and perception experiments. I've included the setups, what I contributed, and some of the problems I ran into—not only the final demos.</p>
  </header>
  <div class="research-project-grid">
    {% assign sorted_projects = site.projects | sort: 'importance' %}
    {% for project in sorted_projects %}
      {% include research_project_card.liquid %}
    {% endfor %}
  </div>
</div>
