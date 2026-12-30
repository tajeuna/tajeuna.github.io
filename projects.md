---
layout: page
title: Funding & Partnerships
eyebrow: Research Funding
lead: Research supported by NSERC, Mitacs and IMC², with community and industry partners.
permalink: /projects/
seo_title: "Funding & Partnerships"
description: "Research funding led by Etienne Gael Tajeuna, including an NSERC Discovery Grant (2025–2030), Mitacs projects and IMC², with community and industry partners."
---
{%- assign pi_total = 0 -%}{%- assign pi_n = 0 -%}{%- assign co_total = 0 -%}{%- assign co_n = 0 -%}
{%- for a in site.data.funding %}{% for p in a.programs %}{% for g in p.grants %}{% if g.status == "awarded" and g.verified %}
  {%- if g.role == "Principal Investigator" %}{% assign pi_total = pi_total | plus: g.amount %}{% assign pi_n = pi_n | plus: 1 %}
  {%- elsif g.role == "Co-Investigator" %}{% assign co_total = co_total | plus: g.amount %}{% assign co_n = co_n | plus: 1 %}{% endif %}
{%- endif %}{% endfor %}{% endfor %}{% endfor -%}

<div class="cv-summary">
  <div><p class="k">As Principal Investigator</p><p><strong>CAD {% include money.html n=pi_total %}</strong> across {{ pi_n }} awarded projects</p></div>
  <div><p class="k">As Co-Investigator</p><p><strong>CAD {% include money.html n=co_total %}</strong> project value, {{ co_n }} awarded project</p></div>
  <div><p class="k">Main program</p><p>NSERC Discovery Grant, 2025–2030, on context modeling of dynamic complex systems</p></div>
</div>

Amounts are total awarded project values in Canadian dollars, as of {{ site.data.profile.as_of | date: "%B %Y" }}. Principal Investigator and Co-Investigator amounts are reported separately and are not added together.

## Grants by funding agency

{% include funding.html %}

## How the projects fit the research program

- **NSERC Discovery Grant**: the core of the program. It funds the [structural and temporal learning]({{ '/research/' | relative_url }}#structural-learning) work on graph structures, temporal models and survival analysis.
- **Mitacs Accelerate**: brings [explainable graph intelligence]({{ '/research/' | relative_url }}#explainable-graph-intelligence) to partner problems, through neuro-symbolic semantic matching with SOCODEVI and cognitive passport modeling with Hulotech.
- **Mitacs Globalink**: international research interns working on sports-context event prediction and on GraphRAG for co-evolving time series.
- **IMC²**: graph models for differentially private data analysis, part of the [cybersecurity]({{ '/research/#cybersecurity' | relative_url }}) work.

## Partnerships

- **[SOCODEVI](https://socodevi.org/)**: community partnership (NGO) through Mitacs Accelerate
- **Hulotech**: industry partnership through Mitacs Accelerate

I am open to applied research collaborations in AI, predictive analytics, knowledge graphs and cybersecurity. Please [get in touch]({{ '/contact/' | relative_url }}).
