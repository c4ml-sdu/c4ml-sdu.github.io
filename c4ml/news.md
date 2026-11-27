---
layout: page
title: News
permalink: /news/
lead: "Announcements, releases, and research highlights from the center."
container: wide
wide: true
---
<div class="news-page-list">
  {% for post in site.posts %}
  <a class="news-page-item" href="{{ post.url | relative_url }}">
    {% if post.image %}
      <img class="news-page-thumb" src="{{ post.image | relative_url }}" alt="{{ post.image_alt | default: post.title }}" loading="lazy" />
    {% else %}
      <span class="news-page-thumb news-thumb-placeholder placeholder-{{ forloop.index | modulo: 3 }}">
        <img src="{{ '/assets/images/favicon-96.png' | relative_url }}" alt="" />
      </span>
    {% endif %}
    <div>
      <p class="news-date">{{ post.date | date: "%d %B %Y" }}</p>
      <h2>{{ post.title }}</h2>
      <p>{{ post.excerpt | strip_html | normalize_whitespace | truncate: 210 }}</p>
    </div>
    <span class="news-page-arrow">{% include icon.html name="arrow-right" %}</span>
  </a>
  {% endfor %}
</div>