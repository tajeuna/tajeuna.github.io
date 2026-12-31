---
layout: page
title: Curriculum Vitae
eyebrow: Academic Profile
lead: Assistant Professor of Computer Science · Director, Computer Science Program · Université du Québec en Outaouais
permalink: /cv/
seo_title: "Curriculum Vitae"
description: "Curriculum vitae of Etienne Gael Tajeuna, Ph.D.: appointments, education, funding, publications, supervision, teaching and service. PDF version available."
---
{%- assign P = site.data.profile -%}
{%- assign cur = site.data.students.students | where: "status", "current" -%}
{%- assign done = site.data.students.students | where: "status", "completed" -%}
{%- assign published = site.data.publications | where: "status", "published" -%}
{%- assign accepted = site.data.publications | where: "status", "accepted" -%}
{%- assign pre = site.data.publications | where: "status", "preprint" -%}

<div class="info-box cv-actions">
  <p>Contact: <a href="mailto:{{ P.identity.email }}">{{ P.identity.email }}</a><br><span class="cv-updated">Last updated {{ P.as_of | date: "%B %-d, %Y" }}</span></p>
  <a class="btn-download" href="{{ '/assets/cv/Etienne_Tajeuna_CV.pdf' | relative_url }}" download>
    <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M4 19h16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
    Download CV (PDF)
  </a>
</div>

<div class="cv-summary">
  <div><p class="k">Position</p><p>Assistant Professor of Computer Science and Director of the Computer Science Program, Université du Québec en Outaouais. Adjunct Professor (professeur associé), UQAM.</p></div>
  <div><p class="k">Research</p><p>Graph learning, co-evolving time series, survival analysis and explainable AI for dynamic complex systems; applications in cybersecurity.</p></div>
  <div><p class="k">Record</p><p>NSERC Discovery Grant (PI, 2025–2030) · {{ cur.size }} current and {{ done.size }} former students · {{ published.size }} published papers, {{ accepted.size }} accepted, {{ pre.size }} preprints</p></div>
</div>

<nav class="cv-nav" aria-label="CV sections">
  <a href="#appointments">Appointments</a>
  <a href="#education">Education</a>
  <a href="#funding">Funding</a>
  <a href="#publications">Publications</a>
  <a href="#supervision">Supervision</a>
  <a href="#teaching">Teaching</a>
  <a href="#service">Service</a>
  <a href="#research-experience">Research experience</a>
  <a href="#industry">Industry</a>
  <a href="#awards">Awards</a>
</nav>

## Academic appointments {#appointments}

**Université du Québec en Outaouais (UQO)**
- Director, Computer Science Program — since May 2026
- Assistant Professor of Computer Science — since May 2024

**Université du Québec à Montréal (UQAM)**
- Adjunct Professor (professeur associé) — since April 2024

**Université Laval**
- Postdoctoral Fellow in Machine Learning — January 2021 – May 2024 (supervisors: Prof. Pascal Germain and Prof. Jacques Corbeil)

**Université de Sherbrooke**
- Research Assistant — January–May 2024 (with Prof. Shengrui Wang and Prof. Djemel Ziou)
- Lecturer — 2022–2023

**McGill University, School of Continuing Studies**
- Faculty Lecturer — 2022–2024

## Education {#education}

**Ph.D. in Computer Science** — Data Mining / Machine Learning<br>
Université de Sherbrooke, Quebec, Canada · 2015–2020<br>
*Survival analysis model for predicting the evolution of dynamic graphs: applications to social networks and co-evolving time series*

**M.Sc. in Computer Science** — Data Mining / Machine Learning<br>
Université de Sherbrooke, Quebec, Canada · 2013–2015<br>
*Tracking communities in dynamic social networks*

**Master's in Computer Science** — Computer Methods Applied to Business Management (MIAGE)<br>
Université de Picardie Jules Verne, Amiens, France · 2012–2013

**Bachelor's Degree (Licence) in Computer Science**<br>
University of Yaoundé I, Cameroon · 2010–2011

## Research funding {#funding}

{% include funding.html %}

## Publications {#publications}

{{ published.size }} published, {{ accepted.size }} accepted and {{ pre.size }} preprints. Profiles: [Google Scholar]({{ P.profiles.google_scholar.url }}) · [DBLP]({{ P.profiles.dblp.url }}) · [ORCID]({{ P.profiles.orcid.url }}).

### Journals

{% include pub-numbered.html type="journal" %}

### Conferences

{% include pub-numbered.html type="conference" %}

### Preprints

{% include pub-numbered.html type="preprint" %}

## Student supervision {#supervision}

{{ cur.size }} current and {{ done.size }} former students, as of {{ site.data.students.as_of | date: "%B %Y" }}. Research topics are also listed on the [Students]({{ '/students/' | relative_url }}) page.

### Current

{% include students-list.html status="current" %}

### Completed

{% include students-list.html status="completed" %}

## Teaching {#teaching}

{% for inst in site.data.teaching.institutions %}
**{{ inst.institution }}**{% if inst.period %} · {{ inst.period }}{% endif %}
{% for c in inst.courses %}
- {% if c.code != "" %}{{ c.code }} {% endif %}{{ c.title }}{% if c.role == "teaching-assistant" %} (teaching assistant){% endif %}{% if c.terms and inst.period == nil %} — {{ c.terms | join: ", " }}{% endif %}{% endfor %}
{% endfor %}

## Service and peer review {#service}

{% assign svc = P.service | where: "verified", true %}
{% for s in svc %}
- {{ s.role }}, {% if s.type == "editorial" %}*{{ s.body | replace: " (Elsevier)", "" }}* (Elsevier){% else %}{{ s.body }}{% endif %}{% endfor %}
- Reviewer for international conferences and journals in machine learning and data mining

## Research experience {#research-experience}

**LARIM, Université du Québec en Outaouais** · since 2025<br>
Collaborations with Prof. Rokia Missaoui and Prof. Nadia Baaziz on formal concept analysis, logical rule extraction, and knowledge graph modeling for image recognition.

**Université de Sherbrooke** · 2024 — Research Assistant
- With Prof. Shengrui Wang: explainable models for identifying and predicting regimes in co-evolving time series, including modeling causal dependencies among synchronous series.
- With Prof. Djemel Ziou: reinforcement learning-assisted sampling for time series clustering.

**Université Laval** · 2021–2024 — Postdoctoral Fellow
- Graph structure representation for event prediction in georeferenced data.
- Deep survival analysis for risk modeling.
- Predicting the degeneration of substructures in evolving graphs.

## Industry experience {#industry}

**Intact Insurance**, Montreal — Applied Research Scientist · 2022–2023<br>
Modeling insured driver behavior; spatio-temporal modeling to predict abnormal driving behavior.

**TouchTunes**, Montreal — Senior Data Scientist · 2022–2023<br>
Statistical and machine learning methods for business needs; pattern and anomaly detection.

**Ciena**, Ottawa — Data Scientist · 2020–2021<br>
Algorithms for automated data exploration; predicting early symptoms of failure in a production line.

**SAP**, Montreal — Applied Research Scientist · 2016–2018<br>
Profiling customers' electricity consumption and forecasting electricity load.

**Canada Research Chair in Applied Epistemology**, Sherbrooke — Data Engineer · 2016–2017<br>
Database cleaning and exploration.

## Awards and honors {#awards}

- Mitacs Elevate Fellowship (CAD $60,000) — 2020
- Mitacs Accelerate Fellowship (CAD $30,000) — 2020
- BMO Financial Group Academic Excellence Scholarship (CAD $2,000) — 2017
