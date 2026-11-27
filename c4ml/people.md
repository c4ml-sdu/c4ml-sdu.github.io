---
layout: page
title: People
permalink: /people/
lead: "The faculty, postdocs and research staff who make up the centre."
container: wide
wide: true
---
{% for section in site.data.people.sections %}
{% assign section_id = section.title | slugify %}
<section class="people-section" aria-labelledby="{{ section_id }}-heading">
  <div class="people-section-head">
    <h2 id="{{ section_id }}-heading">{{ section.title }}</h2>
    <span class="people-count">{{ section.members.size }} {% if section.members.size == 1 %}person{% else %}people{% endif %}</span>
  </div>

  <div class="people-grid">
    {% for person in section.members %}
    <article class="person-card">
      {% if person.image %}
        <img class="person-photo" src="{{ person.image | relative_url }}" alt="Portrait of {{ person.name }}" loading="lazy" />
      {% else %}
        <span class="person-photo person-photo-placeholder">
          <span>{{ person.name | slice: 0 }}</span>
        </span>
      {% endif %}
      <div class="person-body">
        <h3 class="person-name">{{ person.name }}</h3>
        <p class="person-role">{{ person.role }}{% if person.affiliation and person.affiliation != 'University of Southern Denmark (SDU)' %} · {{ person.affiliation }}{% endif %}</p>
        {% if person.areas.size > 0 %}
          <p class="person-areas">{{ person.areas | join: " · " }}</p>
        {% endif %}
        {% if person.bio %}
          <p class="person-bio">{{ person.bio | strip_html | normalize_whitespace }}</p>
        {% endif %}
        <div class="person-links" aria-label="Profile links for {{ person.name }}">
          {% if person.email %}
            <a class="icon-link" href="mailto:{{ person.email }}" aria-label="Email {{ person.name }}" title="Email">{% include icon.html name="mail" %}</a>
          {% endif %}
          {% if person.links.webpage %}
            <a class="icon-link" href="{{ person.links.webpage }}" target="_blank" rel="noopener" aria-label="{{ person.name }} website" title="Website">{% include icon.html name="globe" %}</a>
          {% endif %}
          {% if person.links.github %}
            <a class="icon-link" href="{{ person.links.github }}" target="_blank" rel="noopener" aria-label="{{ person.name }} on GitHub" title="GitHub">{% include icon.html name="github" %}</a>
          {% endif %}
          {% if person.links.scholar %}
            <a class="icon-link" href="{{ person.links.scholar }}" target="_blank" rel="noopener" aria-label="{{ person.name }} on Google Scholar" title="Google Scholar">{% include icon.html name="scholar" %}</a>
          {% endif %}
          {% if person.links.linkedin %}
            <a class="icon-link" href="{{ person.links.linkedin }}" target="_blank" rel="noopener" aria-label="{{ person.name }} on LinkedIn" title="LinkedIn">{% include icon.html name="linkedin" %}</a>
          {% endif %}
          {% if person.links.orcid %}
            <a class="icon-link" href="{{ person.links.orcid }}" target="_blank" rel="noopener" aria-label="{{ person.name }} ORCID" title="ORCID">{% include icon.html name="orcid" %}</a>
          {% endif %}
        </div>
      </div>
    </article>
    {% endfor %}
  </div>
</section>
{% endfor %}

<p class="people-note">
  PhD positions and other vacancies are advertised on
  <a href="https://www.sdu.dk/en/om-sdu/job-sdu" target="_blank" rel="noopener">SDU’s job portal</a>.
</p>