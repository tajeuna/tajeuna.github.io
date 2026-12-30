---
layout: page
title: Contact
eyebrow: Get in Touch
lead: Questions about research, supervision or collaboration? I am glad to hear from you.
permalink: /contact/
seo_title: "Contact"
description: "Contact Etienne Gael Tajeuna at the Université du Québec en Outaouais (UQO), Gatineau, for research collaboration, supervision or academic inquiries."
---
{%- assign P = site.data.profile -%}

<div class="contact-grid">
<div class="contact-card">
  <span class="label">Name</span>
  <div class="value">{{ P.identity.preferred_name }}, {{ P.identity.credentials }}</div>

  <span class="label">Position</span>
  <div class="value">{% for a in P.current_appointments %}{% if a.verified and a.institution contains "Outaouais" %}{{ a.title }}<br>{% endif %}{% endfor %}</div>

  <span class="label">Institution</span>
  <div class="value">Département d'informatique et d'ingénierie<br>Université du Québec en Outaouais<br>Gatineau, Quebec, Canada</div>

  <span class="label">Email</span>
  <div class="value"><a href="mailto:{{ P.identity.email }}">{{ P.identity.email }}</a></div>
</div>

<div class="contact-card">
  <span class="label">Academic profiles</span>
  <ul class="profile-list">
    {%- for pr in P.profiles %}{% assign v = pr[1] %}
    {%- if v.verified and v.url != "" and v.show != false and pr[0] != "website" %}
    <li><a href="{{ v.url }}" rel="me noopener">{{ v.label }}</a></li>
    {%- endif %}{% endfor %}
  </ul>
</div>
</div>

## Collaboration

I welcome collaborations with academic and industry partners on graph learning, co-evolving time series, survival analysis, knowledge graphs and cybersecurity, including partnership projects through programs such as Mitacs. Please write to me by email with a short description of your project.

<style>
.contact-grid { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 1.25rem; align-items: start; margin-bottom: 1rem; }
.contact-grid .contact-card { max-width: none; padding: 1.75rem; }
.prose ul.profile-list li { padding-left: 1.25rem; }
@media (max-width: 760px) { .contact-grid { grid-template-columns: 1fr; } }
</style>
