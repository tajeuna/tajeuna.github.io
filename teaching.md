---
layout: page
title: Teaching
eyebrow: Teaching & Education
lead: Undergraduate and graduate courses in databases, data mining, machine learning, recommender systems, the semantic web and cybersecurity, taught in French and English.
permalink: /teaching/
seo_title: "Teaching"
description: "Courses taught by Etienne Gael Tajeuna at UQO, McGill and Université de Sherbrooke: databases, data mining, machine learning, recommender systems and semantic web."
---
{%- assign T = site.data.teaching -%}

<nav class="cv-nav" aria-label="Teaching sections">
  <a href="#philosophy">Philosophy</a>
  <a href="#approach">Approach</a>
  <a href="#curriculum">Curriculum development</a>
  <a href="#evaluations">Evaluations</a>
  <a href="#courses">Courses</a>
</nav>

## Teaching philosophy {#philosophy}

Learning flourishes in interactive, research-driven and student-centered environments. I see teaching as a collaborative process in which students actively build knowledge rather than receive it. In computer science, where tools change quickly, the aim is graduates who master the foundations well enough to keep adapting and innovating throughout their careers.

I bring my research in graph representation learning, temporal modeling and predictive analytics into lectures and assignments, so that students see course material as an active field of inquiry with open questions, not settled doctrine.

## Approach and examples {#approach}

<div class="card-grid">
<div class="card">
<h3>Project-based learning</h3>
<p>Courses are built around authentic projects. In machine learning, students develop fraud detection, customer segmentation and time-series forecasting tools on real-world datasets.</p>
</div>
<div class="card">
<h3>End-to-end systems</h3>
<p>In database courses, students design and implement complete systems, from requirements analysis to query optimization, and present them in technical reports and presentations.</p>
</div>
<div class="card">
<h3>Across disciplines</h3>
<p>Examples come from cybersecurity, social network analysis and gene ontology, to show how the same machine learning methods carry across domains and to prepare students to work with experts from other fields.</p>
</div>
</div>

## Curriculum development {#curriculum}

{% for inst in T.institutions %}{% for c in inst.courses %}{% if c.kind == "developed" %}
- **{{ c.code }} {{ c.title }}** ({{ inst.institution | split: " (" | last | remove: ")" }}): {{ c.note }}.{% endif %}{% endfor %}{% endfor %}

## Teaching evaluations {#evaluations}

{% for e in T.evaluations %}
<div class="info-box">
  <p><strong>{{ e.course }} {{ e.title }}, {{ e.term }}</strong>: student evaluation score of <strong>{{ e.score }}/{{ e.scale }}</strong> ({{ e.comparison_label }}: {{ e.comparison }}/{{ e.scale }}). {{ e.note }}.</p>
</div>
{% endfor %}

## Courses {#courses}

Teaching languages: {{ T.teaching_languages | join: " and " }}.

{% for inst in T.institutions %}
### {{ inst.institution }}{% if inst.period %} <span class="t-period">{{ inst.period }}</span>{% endif %}

{% assign grad = inst.courses | where: "level", "graduate" %}{% assign ug = inst.courses | where: "level", "undergraduate" %}{% assign ce = inst.courses | where: "level", "continuing-education" %}{% assign ws = inst.courses | where: "level", "workshop" %}
{% if grad.size > 0 %}<p class="t-level">Graduate</p>
<ul>{% for c in grad %}<li><strong>{{ c.code }}</strong> {{ c.title }}{% if c.kind == "developed" %} <span class="pub-status pub-status-acc">Developed</span>{% endif %}{% if c.terms %} <span class="stu-date">{{ c.terms | join: ", " }}</span>{% endif %}</li>{% endfor %}</ul>{% endif %}
{% if ug.size > 0 %}<p class="t-level">Undergraduate</p>
<ul>{% for c in ug %}<li><strong>{{ c.code }}</strong> {{ c.title }}{% if c.role == "teaching-assistant" %} (teaching assistant: labs and grading){% endif %}{% if c.terms %} <span class="stu-date">{{ c.terms | join: ", " }}</span>{% endif %}</li>{% endfor %}</ul>{% endif %}
{% if ce.size > 0 %}<p class="t-level">Continuing education</p>
<ul>{% for c in ce %}<li>{% if c.code != "" %}<strong>{{ c.code }}</strong> {% endif %}{{ c.title }}{% if c.terms %} <span class="stu-date">{{ c.terms | join: ", " }}</span>{% endif %}</li>{% endfor %}</ul>{% endif %}
{% if ws.size > 0 %}<p class="t-level">Professional training</p>
<ul>{% for c in ws %}<li>{% if c.code != "" %}<strong>{{ c.code }}</strong> {% endif %}{{ c.title }}{% if c.terms %} <span class="stu-date">{{ c.terms | join: ", " }}</span>{% endif %}</li>{% endfor %}</ul>{% endif %}
{% endfor %}

<style>
.t-period { font-family: var(--mono); font-size: .8rem; color: var(--text-muted); font-weight: 400; margin-left: .4rem; }
.prose .t-level { font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; color: var(--teal); font-weight: 500; margin: .8rem 0 .2rem; }
</style>
