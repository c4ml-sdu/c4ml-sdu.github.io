---
layout: page
title: Projects
permalink: /projects/
lead: "Funding figures first, then the projects they support and the bodies behind them."
container: wide
wide: true
---
{% assign ongoing = site.data.projects | where: "status", "ongoing" %}
{% assign completed = site.data.projects | where: "status", "completed" %}
{% assign funding = site.data.funding %}
{% assign total_publications = 0 %}
{% for lab in site.data.labs %}
  {% assign total_publications = total_publications | plus: lab.publications %}
{% endfor %}
{% assign adin = site.data.labs | where: "key", "adin" | first %}
{% assign onlp = site.data.labs | where: "key", "onlp" | first %}

<section class="projects-funding" id="funding" style="margin-top: 0; padding-top: 0; border-top: 0;">
  <div class="section-head">
    <div>
      <h2>Funding figures</h2>
    </div>
    <p>
      Running totals for current and completed projects, including DFM and
      MIST from OdenseNLP.
    </p>
  </div>

  <div class="funding-summary">
    <article class="funding-summary-card total">
      <span class="funding-summary-label">Total acquired</span>
      <strong class="funding-summary-value">{{ funding.total.total_dkk }}</strong>
      <span class="funding-summary-meta">{{ funding.total.total_eur }} across current and completed projects</span>
    </article>
    <article class="funding-summary-card">
      <span class="funding-summary-label">Current</span>
      <strong class="funding-summary-value">{{ funding.current.total_dkk }}</strong>
      <span class="funding-summary-meta">{{ funding.current.total_eur }} · {{ funding.current.project_count }} ongoing funded projects</span>
    </article>
    <article class="funding-summary-card">
      <span class="funding-summary-label">Historic</span>
      <strong class="funding-summary-value">{{ funding.historic.total_dkk }}</strong>
      <span class="funding-summary-meta">{{ funding.historic.total_eur }} · {{ funding.historic.project_count }} completed projects</span>
    </article>
  </div>
</section>

<section class="resource-section">
  <div class="resource-head">
    <h2>Ongoing projects</h2>
    <p>{{ ongoing.size }} current projects across the centre.</p>
  </div>

  <div class="projects-grid projects-grid-2">
    {% for project in ongoing %}
    <article class="project-card project-card-rich">
      <div class="project-card-top">
        <span class="project-badge">{{ project.group }}</span>
        <span class="project-status">{{ project.status }}</span>
      </div>
      <h3>
        {% if project.link %}
          <a href="{{ project.link }}" target="_blank" rel="noopener">{{ project.title }}</a>
        {% else %}
          {{ project.title }}
        {% endif %}
      </h3>
      <p class="project-funder">{{ project.funder }}</p>
      {% capture project_meta %}{{ project.amount_display }}{% if project.duration and project.duration != "" %} · {{ project.duration }}{% endif %}{% if project.role and project.role != "" %} · {{ project.role }}{% endif %}{% endcapture %}
      <p class="project-meta">{{ project_meta | strip }}</p>
      <p>{{ project.description }}</p>
      {% if project.goals %}
        <details class="project-details">
          <summary>Goals &amp; expected outcomes</summary>
          <p>{{ project.goals }}</p>
        </details>
      {% endif %}
    </article>
    {% endfor %}
  </div>
</section>

<section class="projects-completed">
  <div class="resource-head">
    <h2>Completed projects</h2>
    <p>{{ completed.size }} completed ADIN Lab projects with documented outcomes.</p>
  </div>

  <div class="projects-grid projects-grid-2">
    {% for project in completed %}
    <article class="project-card project-card-rich">
      <div class="project-card-top">
        <span class="project-badge">{{ project.group }}</span>
        <span class="project-status">{{ project.status }}</span>
      </div>
      <h3>{{ project.title }}</h3>
      <p class="project-funder">{{ project.funder }}</p>
      {% capture project_meta %}{{ project.amount_display }}{% if project.duration and project.duration != "" %} · {{ project.duration }}{% endif %}{% if project.role and project.role != "" %} · {{ project.role }}{% endif %}{% endcapture %}
      <p class="project-meta">{{ project_meta | strip }}</p>
      <p>{{ project.description }}</p>
      {% if project.key_result %}
        <details class="project-details">
          <summary>Key result</summary>
          <p>{{ project.key_result }}</p>
        </details>
      {% endif %}
    </article>
    {% endfor %}
  </div>
</section>

<section class="projects-funding" id="funding-bodies">
  <div class="section-head">
    <div>
      <h2>Who funds the work</h2>
    </div>
    <p>
      Current and historic funders of the centre's projects, with the grants they
      support.
    </p>
  </div>

  <div class="funding-grid">
    {% for body in funding.partners %}
    <article class="funder-card">
      <div class="funder-logo-tile{% if body.logo_wide %} funder-logo-tile-wide{% endif %}">
        {% if body.logo %}
          <img src="{{ body.logo | relative_url }}" alt="{{ body.logo_alt | default: body.name }}" loading="lazy" />
        {% else %}
          <span class="funder-mark">{{ body.mark | default: body.name | slice: 0, 3 | upcase }}</span>
        {% endif %}
      </div>
      <div>
        <p class="funder-status">{{ body.status }}</p>
        <h3>{{ body.name }}</h3>
        <p>{{ body.detail }}</p>
      </div>
    </article>
    {% endfor %}
  </div>

  <p class="funding-note" style="margin-top: 1.5rem;">
    Documented funding across both labs: {{ funding.current.total_dkk }} current
    and {{ funding.historic.total_dkk }} historic.
  </p>
</section>

<section class="output-section">
  <div class="section-head">
    <div>
      <h2>Publications and repositories</h2>
    </div>
    <p>
      {{ total_publications }} publications and the associated code are maintained
      by the two founding groups on their own websites and repositories.
    </p>
  </div>

  <div class="output-grid">
    <article class="output-card">
      <div class="output-card-head">
        <img class="output-logo" src="{{ adin.logo | relative_url }}" alt="{{ adin.logo_alt }}" width="52" height="52" loading="lazy" />
        <div>
          <p class="output-kicker">{{ adin.short_name }}</p>
          <h3>{{ adin.name }}</h3>
        </div>
      </div>
      <p>Publications and research software from the adaptive intelligence group.</p>
      <p class="output-count">{% include icon.html name="book" %}<strong>{{ adin.publications }}</strong> publications</p>
      <div class="output-links">
        <a href="{{ adin.publications_url }}" target="_blank" rel="noopener">Publications {% include icon.html name="arrow-up-right" %}</a>
        <a href="{{ adin.repositories_url }}" target="_blank" rel="noopener">GitHub {% include icon.html name="arrow-up-right" %}</a>
      </div>
    </article>

    <article class="output-card">
      <div class="output-card-head">
        <img class="output-logo" src="{{ onlp.logo | relative_url }}" alt="{{ onlp.logo_alt }}" width="52" height="52" loading="lazy" />
        <div>
          <p class="output-kicker">{{ onlp.short_name }}</p>
          <h3>{{ onlp.name }}</h3>
        </div>
      </div>
      <p>Publications, models, data, and code from the natural language processing group.</p>
      <p class="output-count">{% include icon.html name="book" %}<strong>{{ onlp.publications }}</strong> publications</p>
      <div class="output-links">
        <a href="{{ onlp.publications_url }}" target="_blank" rel="noopener">Publications {% include icon.html name="arrow-up-right" %}</a>
        <a href="{{ onlp.repositories_url }}" target="_blank" rel="noopener">GitHub {% include icon.html name="arrow-up-right" %}</a>
      </div>
    </article>
  </div>
</section>