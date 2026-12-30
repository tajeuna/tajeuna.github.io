---
layout: page
title: Publications
eyebrow: Scholarly Work
lead: Journal articles, conference papers and preprints in graph learning, co-evolving time series, survival analysis and their applications.
permalink: /publications/
seo_title: "Publications"
description: "Journal articles, conference papers and preprints by Etienne Gael Tajeuna on graph representation learning, co-evolving time series and survival analysis."
---
{%- assign P = site.data.profile.profiles -%}
{%- assign all = site.data.publications -%}
{%- assign journals = all | where: "type", "journal" -%}
{%- assign confs = all | where: "type", "conference" -%}
{%- assign pre = all | where: "type", "preprint" -%}
{%- assign published = all | where: "status", "published" -%}
{%- assign accepted = all | where: "status", "accepted" -%}

<nav class="pub-jump" aria-label="Publication categories">
  <a href="#selected">Selected</a>
  <a href="#journal-articles">Journal articles<span class="n">{{ journals.size }}</span></a>
  <a href="#conference-papers">Conference papers<span class="n">{{ confs.size }}</span></a>
  <a href="#preprints">Preprints<span class="n">{{ pre.size }}</span></a>
</nav>

<div class="info-box">
  <p>{{ published.size }} published papers, {{ accepted.size }} accepted and {{ pre.size }} preprints, as of {{ site.data.profile.as_of | date: "%B %Y" }}. Statuses and DOIs are checked against Crossref and arXiv. See also <a href="{{ P.google_scholar.url }}">Google Scholar</a> and <a href="{{ P.dblp.url }}">DBLP</a>.</p>
</div>

## Selected publications {#selected}

Representative contributions to graph learning, co-evolving time series and survival analysis.

{% include selected-pubs.html %}

## Journal articles {#journal-articles}

{% include pub-list.html type="journal" %}

## Conference papers {#conference-papers}

{% include pub-list.html type="conference" %}

## Preprints {#preprints}

Not yet peer-reviewed publications.

{% include pub-list.html type="preprint" %}
