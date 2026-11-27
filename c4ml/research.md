---
layout: page
title: Research
permalink: /research/
lead: "We study the foundations of machine learning systems that must operate outside the lab: adaptive, language-aware, and accountable."
container: wide
wide: true
---
<section class="research-intro-grid">
  <div>
    <h2>From reliable predictions to reliable systems.</h2>
    <p>
      Machine learning is most useful when it keeps working after the training set
      is gone. That simple observation connects our work on uncertainty, continual
      adaptation, language, interpretability, and efficient training. Across the
      center, we ask how a learning system can know what it does not know, update
      without forgetting, understand language and people, and remain efficient and
      safe while it does so.
    </p>
    <p>
      C4ML inherits two complementary traditions. From ADIN Lab comes a
      problem-driven agenda around adaptive intelligence, organised around three
      root problems. From OdenseNLP comes a practice of building open language
      technology for real languages and real institutions. The center puts these
      traditions to work on the same systems.
    </p>
  </div>

  <div class="question-cards" aria-label="Root problems">
    <article class="question-card green">
      <span class="q-label">Epistemic</span>
      <p>Can a model represent what it perceives with uncertainty it can actually trust?</p>
    </article>
    <article class="question-card blue">
      <span class="q-label">Synergetic</span>
      <p>Can an agent adapt when the world, the language, or the task changes underneath it?</p>
    </article>
    <article class="question-card purple">
      <span class="q-label">Non-asymptotic</span>
      <p>Can we say something finite and useful about performance before the data runs out?</p>
    </article>
  </div>
</section>

{%- if site.brand_style == 'sdu' %}
<section class="thesis-band" aria-labelledby="thesis-title">
  <div class="thesis-grid">
    <div>
      <h2 class="thesis-quote" id="thesis-title">A model is only as good as what it knows it doesn’t know.</h2>
    </div>
    <nav class="thesis-index" aria-label="The four research fronts">
      <a class="thesis-link" href="#adaptive-intelligence">
        <span class="thesis-swatch sand" aria-hidden="true"></span>
        <span class="thesis-num">01</span>
        <span class="thesis-name">Adaptive intelligence</span>
      </a>
      <a class="thesis-link" href="#language-models">
        <span class="thesis-swatch rose" aria-hidden="true"></span>
        <span class="thesis-num">02</span>
        <span class="thesis-name">Language &amp; foundation models</span>
      </a>
      <a class="thesis-link" href="#safety">
        <span class="thesis-swatch green" aria-hidden="true"></span>
        <span class="thesis-num">03</span>
        <span class="thesis-name">Safety &amp; interpretability</span>
      </a>
      <a class="thesis-link" href="#efficient-ml">
        <span class="thesis-swatch yellow" aria-hidden="true"></span>
        <span class="thesis-num">04</span>
        <span class="thesis-name">Efficient learning</span>
      </a>
    </nav>
  </div>
</section>
{%- endif %}

<section style="margin-top: 4rem;">
  <div class="section-head">
    <div>
      <h2>Four fronts</h2>
    </div>
    <a class="section-link" href="{{ '/projects/' | relative_url }}">
      Projects &amp; funding {% include icon.html name="arrow-up-right" %}
    </a>
  </div>

  <div class="pillar-list">
    <article class="pillar green" id="adaptive-intelligence">
      <span class="pillar-icon">{% include icon.html name="activity" %}</span>
      <div>
        <h2>Adaptive intelligence</h2>
        <p>
          We develop agents that learn and adapt throughout their lifetime. The
          central difficulty is not learning a task, but knowing when the task has
          changed, how much of the past still applies, and how to act when the
          answer is uncertain.
        </p>
        <ul class="pillar-points">
          <li>Reinforcement learning and actor–critic methods</li>
          <li>Continual and lifelong learning</li>
          <li>Uncertainty-aware exploration and decision-making</li>
          <li>Representation learning for control and planning</li>
          <li>Non-stationary bandits and sequential decision-making</li>
        </ul>
        <div class="pillar-papers">
          <a href="https://arxiv.org/abs/2605.06470" target="_blank" rel="noopener">Hitting Time Isomorphism</a>
          <a href="https://arxiv.org/abs/2402.03055" target="_blank" rel="noopener">Deep Exploration with PAC-Bayes</a>
          <a href="https://icml.cc/virtual/2026/poster/61877" target="_blank" rel="noopener">Distributional Active Inference</a>
          <a href="https://openreview.net/forum?id=KTfTwxsVNE" target="_blank" rel="noopener">EPPO</a>
        </div>
      </div>
    </article>

    <article class="pillar blue" id="language-models">
      <span class="pillar-icon">{% include icon.html name="language" %}</span>
      <div>
        <h2>Language &amp; foundation models</h2>
        <p>
          We build and study language models with a particular commitment to Danish
          and neighbouring Scandinavian languages, and to open models, data, and
          evaluation. Our work spans the full stack: architecture, training,
          post-training, data, and benchmarks.
        </p>
        <ul class="pillar-points">
          <li>Danish and multilingual language modelling</li>
          <li>Efficient architectures and mixture-of-experts models</li>
          <li>Open training data and data curation</li>
          <li>Evaluation, linguistic acceptability, and cultural benchmarks</li>
          <li>Language agents and multi-agent communication</li>
        </ul>
        <div class="pillar-papers">
          <a href="https://arxiv.org/abs/2602.08818" target="_blank" rel="noopener">FlexMoRE</a>
          <a href="https://arxiv.org/abs/2512.04799" target="_blank" rel="noopener">DaLA</a>
          <a href="https://aclanthology.org/2025.findings-acl.694/" target="_blank" rel="noopener">Continual Quantization-Aware Pre-Training</a>
          <a href="https://arxiv.org/abs/2608.13517" target="_blank" rel="noopener">DFM Mimir</a>
        </div>
      </div>
    </article>

    <article class="pillar purple" id="safety">
      <span class="pillar-icon">{% include icon.html name="shield" %}</span>
      <div>
        <h2>Safety, interpretability &amp; evaluation</h2>
        <p>
          A model that cannot be inspected, calibrated, or evaluated is difficult
          to trust. We study the internal mechanisms of models, the behaviour of
          agents in multi-agent settings, and the benchmarks we use to decide
          whether a system is ready for use.
        </p>
        <ul class="pillar-points">
          <li>Mechanistic interpretability and activation analysis</li>
          <li>Multi-agent safety and emergent misalignment</li>
          <li>Calibration and reliable uncertainty estimates</li>
          <li>Memorisation, privacy, and training-data leakage</li>
          <li>Benchmarks for language understanding and safety</li>
        </ul>
        <div class="pillar-papers">
          <a href="https://arxiv.org/abs/2605.26045" target="_blank" rel="noopener">Activation Oracles</a>
          <a href="https://arxiv.org/abs/2606.10747" target="_blank" rel="noopener">The Arbiter Agent</a>
          <a href="https://arxiv.org/abs/2605.07462" target="_blank" rel="noopener">The Moltbook Files</a>
          <a href="https://arxiv.org/abs/2610.35827" target="_blank" rel="noopener">Context-Stable Attribution</a>
        </div>
      </div>
    </article>

    <article class="pillar navy" id="efficient-ml">
      <span class="pillar-icon">{% include icon.html name="cpu" %}</span>
      <div>
        <h2>Efficient &amp; distributed learning</h2>
        <p>
          Capability is not enough if a model cannot be trained, shared, or served.
          We work on the systems side of machine learning: low-bit training and
          inference, communication-efficient distributed training, federated model
          development, and tools that make research reproducible.
        </p>
        <ul class="pillar-points">
          <li>Quantization-aware training and 1.58-bit models</li>
          <li>Distributed and network-aware training</li>
          <li>Federated and modular model development</li>
          <li>Long-context inference and model compression</li>
          <li>Open research software and reproducible workflows</li>
        </ul>
        <div class="pillar-papers">
          <a href="https://ojs.aaai.org/index.php/AAAI/article/view/39256" target="_blank" rel="noopener">DeToNATION</a>
          <a href="https://arxiv.org/abs/2602.08818" target="_blank" rel="noopener">FlexMoRE</a>
          <a href="https://github.com/schneiderkamplab/bitlinear" target="_blank" rel="noopener">bitlinear</a>
          <a href="https://github.com/schneiderkamplab/HRM-Text" target="_blank" rel="noopener">HRM-Text</a>
        </div>
      </div>
    </article>
  </div>
</section>

<section style="margin-top: 4.5rem;">
  <h2>Theory and practice, in the same room.</h2>
  <div class="principles-grid">
    <article class="principle">
      <h3>From bounds to agents</h3>
      <p>Finite-sample theory should change the algorithm, not just describe it. We build methods from the guarantees we can prove.</p>
    </article>
    <article class="principle">
      <h3>Open by default</h3>
      <p>Models, data, code, and evaluation tools are released openly whenever licenses and privacy allow.</p>
    </article>
    <article class="principle">
      <h3>Safety by design</h3>
      <p>Interpretability and evaluation are part of model development, not an afterthought once a system is deployed.</p>
    </article>
    <article class="principle">
      <h3>Language and society</h3>
      <p>Danish language technology is infrastructure. We treat it as a public good and a research problem at the same time.</p>
    </article>
  </div>
</section>