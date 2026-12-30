---
layout: page
title: Students
eyebrow: Student Supervision
lead: I supervise and co-supervise doctoral, master's, graduate diploma and undergraduate students in graph learning, co-evolving time series, survival analysis, knowledge graphs and cybersecurity.
permalink: /students/
seo_title: "Students and Supervision"
description: "Doctoral, master's, graduate diploma and undergraduate students supervised by Etienne Gael Tajeuna at UQO in graph learning, time series and cybersecurity."
---
{%- assign S = site.data.students -%}
{%- assign all = S.students | where: "public", true -%}
{%- assign cur = all | where: "status", "current" -%}
{%- assign done = all | where: "status", "completed" -%}
{%- assign levels = "doctoral:Doctoral|research-masters:Research master's|professional-masters:Professional master's|dess:Graduate diploma (DESS)|undergraduate:Undergraduate" | split: "|" -%}

<table class="stu-table">
  <caption>Supervision record as of {{ S.as_of | date: "%B %Y" }}, including co-supervision</caption>
  <thead><tr><th scope="col">Level</th><th scope="col">Current</th><th scope="col">Completed</th></tr></thead>
  <tbody>
  {%- for lv in levels %}{% assign kv = lv | split: ":" %}
    {%- assign c = cur | where: "level", kv[0] -%}{%- assign d = done | where: "level", kv[0] -%}
    <tr><th scope="row">{{ kv[1] }}</th><td>{{ c.size }}</td><td>{{ d.size }}</td></tr>
  {%- endfor %}
  </tbody>
  <tfoot><tr><th scope="row">Total</th><td>{{ cur.size }}</td><td>{{ done.size }}</td></tr></tfoot>
</table>

Students work on the three pillars of the [research program]({{ '/research/' | relative_url }}), structural learning, temporal learning and explainable graph intelligence, and on applications from cybersecurity to health and sports analytics. Most students are enrolled at UQO; others are or were enrolled at UQAM, Université de Sherbrooke, Université Laval, Polytechnique Montréal, the University of Klagenfurt (Austria) and UCAC–ESS (Cameroon).

## Current students {#current}

{% include students-list.html status="current" level=3 %}

## Former students {#former}

{% include students-list.html status="completed" level=3 %}

<style>
.stu-table { width: 100%; max-width: 520px; border-collapse: collapse; margin: 0 0 2rem; background: var(--surface); border: 1px solid var(--border); border-radius: 8px; overflow: hidden; font-size: .92rem; }
.stu-table caption { caption-side: top; text-align: left; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; color: var(--text-muted); padding-bottom: .5rem; }
.stu-table th, .stu-table td { padding: .55rem 1rem; border-bottom: 1px solid var(--border); text-align: left; }
.stu-table td { font-family: var(--mono); text-align: right; }
@media (max-width: 420px) { .stu-table th, .stu-table td { padding: .5rem .6rem; } .stu-table { font-size: .85rem; } }
.stu-table thead th { font-size: .72rem; letter-spacing: .1em; text-transform: uppercase; color: var(--text-muted); font-weight: 500; background: var(--surface2); }
.stu-table thead th:not(:first-child) { text-align: right; }
.stu-table tbody th { font-weight: 400; color: var(--text); }
.stu-table tfoot th, .stu-table tfoot td { font-weight: 600; color: var(--heading); border-bottom: 0; }
.prose ul.stu-list li { color: var(--text); }
.prose ul.stu-list em { color: var(--text-dim); }
</style>
