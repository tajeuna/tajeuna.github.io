---
layout: page
title: Research
eyebrow: Research Program
lead: "Graph Intelligence for Dynamic Complex Systems: graph-based and explainable machine learning methods for modeling, understanding, and predicting complex dynamic systems."
permalink: /research/
seo_title: "Research: Graph Intelligence"
description: "Research program on structural learning, temporal learning and explainable graph intelligence, with applications in cybersecurity, health, energy and sports."
---

<section class="rs-intro" markdown="1">

## The scientific problem {#program}

Social networks, financial markets, power grids and information systems all produce data that is **relational** and **time-evolving**. Entities interact, those interactions change, and the events that matter (a community splitting, a market changing regime, a cyberattack) emerge from that evolving context. Most methods look at structure, time or interpretability separately.

My program models this context explicitly, so that events in dynamic systems can be **predicted** and **explained**. It is organized around three complementary methodological pillars, which feed a set of application domains, with cybersecurity as a major cross-cutting focus.

The program is funded by an **NSERC Discovery Grant** (Principal Investigator, 2025–2030) on context modeling and the analysis of dynamic complex systems through graph structures, temporal models and survival analysis. It is carried out at the Université du Québec en Outaouais, in collaboration with the LARIM laboratory.

</section>

<nav class="rs-map" aria-label="Research program structure">
  <div class="rs-root">
    <span class="rs-root-k">Dynamic complex systems</span>
    <span class="rs-root-v"><span>relational</span> · <span>time-evolving</span> · <span>event-driven</span></span>
  </div>
  <div class="rs-links" aria-hidden="true"></div>
  <ol class="rs-pillars">
    <li><a href="#structural-learning"><span class="rs-tag">A</span><strong>Structural Learning</strong><span>How graph structures form, evolve and disappear</span></a></li>
    <li><a href="#temporal-learning"><span class="rs-tag">B</span><strong>Temporal Learning</strong><span>Dependencies, regimes and time-to-event in co-evolving data</span></a></li>
    <li><a href="#explainable-graph-intelligence"><span class="rs-tag">C</span><strong>Explainable Graph Intelligence</strong><span>Rules, knowledge and context people can inspect</span></a></li>
  </ol>
  <div class="rs-links rs-links-down" aria-hidden="true"></div>
  <div class="rs-apps">
    <a class="rs-apps-k" href="#applications">Applications</a>
    <span><a class="rs-cyber" href="#cybersecurity">Cybersecurity</a> · <a href="#other-domains">Social media · Energy &amp; finance · Health · Education · Sports analytics</a></span>
  </div>
</nav>

<!-- ── PILLAR A ─────────────────────────────────────────── -->
<section class="pillar-sec" aria-labelledby="structural-learning" markdown="1">

<h2 id="structural-learning"><span class="rs-tag">A</span> Structural Learning</h2>

<p class="pillar-q"><strong>Problem.</strong> How do the structures inside a graph (communities, substructures, neighborhoods) form, evolve and disappear, and how can we learn representations that capture these dynamics?</p>

<div class="status-row"><span class="status status-est">Established</span></div>

- **Tracking community evolution** in dynamic social networks, and comparing approaches for doing so (DSAA 2015, MLDM 2016, DSAA 2017).
- **Predicting critical events** that communities undergo (splitting, merging, expanding, shrinking) by combining an autoregressive model of community structure with survival analysis (ACM SAC 2017; IEEE TKDE 2019).
- **Network-based forecasting**: representing consumption data as a network to improve electricity load forecasting (ICDM Workshops 2018).
- **Graph representation learning for vertex classification** (GRAVITY, preprint).

<div class="status-row"><span class="status status-cur">In progress</span></div>

- Modeling the evolution of substructures in dynamic attributed graphs.
- Graph-native classification: a margin perspective on node classification, from support vectors to "frontier nodes".
- Graph models for differentially private data analysis (IMC² project, Co-Investigator).

<p class="pillar-next"><strong>Next.</strong> Inductive methods for evolving graphs that update representations as nodes and edges change, without retraining the whole graph, while keeping the learned embeddings interpretable.</p>

{% include theme-evidence.html theme="structural-learning" %}

</section>

<!-- ── PILLAR B ─────────────────────────────────────────── -->
<section class="pillar-sec" aria-labelledby="temporal-learning" markdown="1">

<h2 id="temporal-learning"><span class="rs-tag">B</span> Temporal Learning</h2>

<p class="pillar-q"><strong>Problem.</strong> Multiple time series rarely evolve in isolation. How can we model the dependencies among co-evolving series, identify the regimes they move through, and predict when events will occur?</p>

<div class="status-row"><span class="status status-est">Established</span></div>

- **Regime shifts in co-evolving time series**: learning behavioral dependencies between series as a dynamic network, and modeling regime transitions with a time-dependent Cox regression model (ACM TKDD 2023).
- **Temporal dependencies at scale**: a temporal graph that captures influences among multiple time series instead of costly pairwise comparisons, applied to financial data (IEEE ICDM 2023).
- **Changing consumption behavior** for electricity load forecasting and customer load profiling (ACM TIST 2021; IEEE COMPSAC 2022).
- **Survival analysis and event prediction**: dynamic Cox regression for motif prediction (IJCNN 2022) and multi-state survival models of sentiment shifts and user attitudes in social media (IEEE COMPSAC 2023; ASONAM 2022, 2023, 2025).
- **In-context learning** for interpretable co-evolving time series forecasting (CAARL, preprint).

<div class="status-row"><span class="status status-cur">In progress</span></div>

- Temporal dynamics and survival analysis in evolving graphs.
- Context modeling to select autoregressive models for co-evolving time series.
- Spatio-temporal modeling of health contexts for resource allocation.
- Modeling the sports context for event prediction (Mitacs Globalink).

<p class="pillar-next"><strong>Next.</strong> Context modeling for longitudinal event prediction: unifying graph structure, temporal dependencies and survival analysis so that the context surrounding an entity informs when an event is likely to happen.</p>

{% include theme-evidence.html theme="temporal-learning" %}

</section>

<!-- ── PILLAR C ─────────────────────────────────────────── -->
<section class="pillar-sec" aria-labelledby="explainable-graph-intelligence" markdown="1">

<h2 id="explainable-graph-intelligence"><span class="rs-tag">C</span> Explainable Graph Intelligence</h2>

<p class="pillar-q"><strong>Problem.</strong> Accurate predictions are not enough when decisions matter. How can graph-based models explain what they predict, through logical rules, symbolic knowledge and context that people can inspect?</p>

<div class="status-row"><span class="status status-est">Established</span></div>

- **Formal concept analysis and logical rule extraction** from knowledge graphs, in collaboration with colleagues at the LARIM laboratory.
- **Interpretable forecasting** of co-evolving time series with in-context learning (CAARL, preprint).

<div class="status-row"><span class="status status-cur">In progress</span></div>

- Neuro-symbolic learning for semantic matching, applied to international development (Mitacs Accelerate, with NGO partner SOCODEVI).
- Cognitive passport modeling in education (Mitacs Accelerate, with industry partner Hulotech).
- Transparent and explainable graph representation learning through neuro-symbolic learning and rule formalization.
- Logical rules extracted from knowledge graphs to forecast co-evolving time series; knowledge-graph modeling for content-based image retrieval and for event prediction in soccer.

<div class="status-row"><span class="status status-plan">Planned</span></div>

- Complex system modeling with GraphRAG, applied to co-evolving time series (Mitacs Globalink, 2027).

<p class="pillar-next"><strong>Next.</strong> Bringing symbolic reasoning and retrieval-augmented generation over graphs (GraphRAG) to dynamic systems, so that predictions come with explanations grounded in explicit knowledge and context.</p>

{% include theme-evidence.html theme="explainable-graph-intelligence" %}

</section>

<p class="rs-students">Many of these projects are carried out with graduate and undergraduate students. See <a href="{{ '/students/' | relative_url }}">current and former students</a> and their thesis topics.</p>

<!-- ── APPLICATIONS ─────────────────────────────────────── -->
<section class="pillar-sec" aria-labelledby="applications" markdown="1">

## Application domains {#applications}

The same methods carry across domains where data is relational and evolves over time. Cybersecurity is a major cross-cutting focus; the other domains below have published or ongoing work.

### Cybersecurity {#cybersecurity}

A growing part of my program addresses the security of networks and information systems, and it draws on all three pillars. Network traffic and security logs are relational (**structural**), attacks unfold over time and are events we want to anticipate before they happen (**temporal**), and analysts need alerts they can understand and act on (**explainable**).

<div class="card-grid">

<div class="card">
<div class="card-icon">🛡️</div>
<h3>Intrusion detection</h3>
<p>Robust detection of intrusions in IoT and enterprise networks, including adversarial ensembles that use GANs to withstand evasion.</p>
</div>

<div class="card">
<div class="card-icon">⏱️</div>
<h3>Early attack prediction</h3>
<p>Causal graph modeling of network traffic to anticipate cyberattacks before they unfold, rather than only flagging them afterwards.</p>
</div>

<div class="card">
<div class="card-icon">📜</div>
<h3>Security log analytics</h3>
<p>Graph-based contextual modeling of security logs to surface anomalous behavior and attack patterns.</p>
</div>

<div class="card">
<div class="card-icon">🔏</div>
<h3>Privacy-preserving analysis</h3>
<p>Graph models for differentially private data analysis and the protection of information systems.</p>
</div>

<div class="card">
<div class="card-icon">📰</div>
<h3>Disinformation detection</h3>
<p>Stance-aware semantic graph learning for the early detection of emerging false narratives.</p>
</div>

</div>

#### Track record in cybersecurity

- **Publications**: *Causal Graph Modeling of Network Traffic for Early Cyberattack Prediction* (FPS 2025, LNCS); *Adversarial Ensemble Framework: Leveraging GANs for Robust Intrusion Detection in IoT Networks* (CRiSIS 2025, LNCS); *Contextual Stance-Aware Semantic Graph Learning for Fake News Detection* (Canadian AI 2026, PMLR)
- **Funding**: Co-Investigator, IMC² project on graph models for differentially private data analysis and the protection of information systems (2026–2027, CAD $72,000)
- **Teaching**: INF6423 Workshop in Cybersecurity and System Reliability (UQO)
- **Supervision**: graph-based network intrusion detection (DESS, 2025–2026); graph-based contextual modeling of security logs (professional master's, Polytechnique Montréal, 2025)
- **Industry**: pattern and anomaly detection at TouchTunes, and early detection of failure symptoms at Ciena

### Other domains {#other-domains}

<div class="card-grid">

<div class="card">
<div class="card-icon">🕸️</div>
<h3>Social media</h3>
<p>Sentiment dynamics, user attitudes, and self-harm prediction.</p>
</div>

<div class="card">
<div class="card-icon">⚡</div>
<h3>Energy &amp; finance</h3>
<p>Electricity load profiling and forecasting, and temporal dependencies in financial time series.</p>
</div>

<div class="card">
<div class="card-icon">🩺</div>
<h3>Health</h3>
<p>Environmental determinants and modelling of schistosomiasis transmission, and spatio-temporal modeling for tropical vector-borne disease prediction using socio-environmental variables.</p>
</div>

<div class="card">
<div class="card-icon">🎓</div>
<h3>Education</h3>
<p>Cognitive passport modeling to represent and follow learners' cognitive profiles.</p>
</div>

<div class="card" id="sports">
<div class="card-icon">🏆</div>
<h3>Sports analytics</h3>
<p>Knowledge-graph and context modeling for event prediction in team sports, evolving temporal networks of matches, and risk-aware modeling in sports betting.</p>
</div>

</div>

</section>

<style>
.rs-intro { margin-bottom: 2rem; }
/* program map */
.rs-map { margin: 1rem 0 3.5rem; display: flex; flex-direction: column; align-items: stretch; }
.rs-root {
  align-self: center; text-align: center;
  background: var(--heading); color: #fff; border-radius: 8px; padding: .75rem 1.5rem;
}
.rs-root-k { display: block; font-family: var(--serif); font-size: 1.3rem; font-weight: 600; }
.rs-root-v span { white-space: nowrap; }
.rs-root-v { display: block; font-size: .78rem; letter-spacing: .08em; text-transform: uppercase; opacity: .85; }
.rs-links { height: 26px; margin: 0 16.66%; border: 1.5px solid var(--border2); border-bottom: 0; border-radius: 8px 8px 0 0; position: relative; }
.rs-links::before { content: ''; position: absolute; left: 50%; top: -14px; height: 14px; border-left: 1.5px solid var(--border2); }
.rs-links::after { content: ''; position: absolute; left: 50%; top: 0; bottom: 0; border-left: 1.5px solid var(--border2); }
.rs-links-down { border: 1.5px solid var(--border2); border-top: 0; border-radius: 0 0 8px 8px; }
.rs-links-down::before { top: auto; bottom: -14px; }
.prose ol.rs-pillars { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
.prose ol.rs-pillars li { padding: 0; font-size: 1rem; }
.rs-pillars a {
  display: flex; flex-direction: column; gap: .3rem; height: 100%;
  background: var(--surface); border: 1px solid var(--border); border-top: 3px solid var(--accent);
  border-radius: 8px; padding: 1rem 1.1rem; color: var(--text); border-bottom: 1px solid var(--border);
}
.rs-pillars li:nth-child(2) a { border-top-color: var(--teal); }
.rs-pillars li:nth-child(3) a { border-top-color: #4f46e5; }
.rs-pillars a:hover { box-shadow: 0 10px 30px rgba(15,23,42,.10); color: var(--text); }
.rs-pillars strong { font-family: var(--serif); font-size: 1.2rem; font-weight: 600; color: var(--heading); line-height: 1.2; }
.rs-pillars span:not(.rs-tag) { font-size: .86rem; color: var(--text-dim); line-height: 1.45; }
.rs-tag {
  display: inline-flex; align-items: center; justify-content: center;
  width: 1.6rem; height: 1.6rem; border-radius: 50%;
  background: var(--accent-dim); color: var(--accent2);
  font-family: var(--mono); font-size: .8rem; font-weight: 400; vertical-align: middle;
}
.rs-apps {
  display: flex; flex-wrap: wrap; gap: .25rem .75rem; align-items: baseline; justify-content: center; text-align: center;
  background: var(--surface); border: 1px solid var(--border); border-left: 3px solid var(--teal);
  border-radius: 8px; padding: .8rem 1.25rem; color: var(--text-dim); font-size: .92rem;
}
.prose .rs-apps a { border-bottom: 0; color: var(--text-dim); }
.prose .rs-apps a:hover { color: var(--accent2); }
.rs-apps-k { font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; color: var(--teal); font-weight: 500; }
.prose .rs-apps .rs-cyber { font-weight: 600; color: var(--heading); border-bottom: 1px solid var(--teal); }

/* pillar sections */
.pillar-sec { margin-top: 3.5rem; scroll-margin-top: calc(var(--nav-h) + 1rem); }
.prose h2[id], .prose h3[id] { scroll-margin-top: calc(var(--nav-h) + 1rem); }
.pillar-sec h2 .rs-tag { width: 2rem; height: 2rem; font-size: 1rem; margin-right: .35rem; }
.prose .pillar-q { font-size: 1.02rem; color: var(--heading); background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 1rem 1.25rem; }
.status-row { margin: 1.25rem 0 .25rem; }
.status { display: inline-block; font-size: .7rem; letter-spacing: .1em; text-transform: uppercase; font-weight: 500; padding: .2em .8em; border-radius: 999px; }
.status-est { background: rgba(37,99,235,.1); color: var(--accent2); }
.status-cur { background: var(--teal-dim); color: var(--teal-ink); }
.status-plan { background: rgba(79,70,229,.1); color: #4338ca; }
.prose .pillar-next { border-left: 3px solid var(--teal); padding-left: 1rem; color: var(--text-dim); }

/* evidence */
.evidence-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; margin: 1.5rem 0 0; }
.ev-col { background: rgba(255,255,255,.7); border: 1px solid var(--border); border-radius: 8px; padding: 1rem 1.25rem; }
.prose .ev-hd { font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; color: var(--text-muted); margin-bottom: .5rem; }
.prose ul.ev-list { margin-bottom: .75rem; }
.prose ul.ev-list li { padding: .45rem 0; border-top: 1px solid var(--border); display: flex; flex-direction: column; }
.prose ul.ev-list li:first-child { border-top: 0; }
.prose ul.ev-list li::before { content: none; }
.ev-title { font-size: .9rem; color: var(--text); line-height: 1.45; }
.prose .ev-title a { border-bottom: 0; color: var(--text); }
.prose .ev-title a:hover { color: var(--accent2); }
.ev-meta { font-size: .78rem; color: var(--text-muted); }
.ev-badge-acc { background: var(--teal-dim) !important; color: var(--teal-ink) !important; }
.ev-badge { display: inline-block; padding: 0 .5em; border-radius: 999px; background: rgba(79,70,229,.1); color: #4338ca; font-size: .72rem; }
.prose .ev-more { font-size: .82rem; font-weight: 500; border-bottom: 0; }
.prose .rs-students { margin-top: 2.5rem; padding: 1rem 1.25rem; background: var(--accent-dim); border-radius: 8px; }
.prose h4 { font-family: var(--serif); font-size: 1.15rem; font-weight: 600; color: var(--heading); margin: 1.5rem 0 .5rem; }

@media (max-width: 760px) {
  .prose ol.rs-pillars { grid-template-columns: 1fr; }
  .rs-links { margin: 0 auto; width: 0; border-radius: 0; border-right: 0; border-top: 0; }
  .rs-links::before, .rs-links::after { display: none; }
  .rs-links-down { border-bottom: 0; }
  .rs-root { align-self: stretch; }
}
</style>
