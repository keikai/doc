---
title: 'Keikai Spreadsheet Javadoc'
permalink: /javadoc/
toc: false
comments: false
share: false
hide_code_link: true
---

{% assign jd = site.data.javadoc %}

<style>
  .jd-latest { margin: 1.5em 0 2.5em; padding: 1.5em 1.75em; background: #fff; border: 1px solid #e3e3e3; border-left: 6px solid #f22000; border-radius: 6px; box-shadow: 0 2px 8px rgba(0,0,0,.06); }
  .jd-latest__label { display: inline-block; padding: .15em .6em; font-size: .7em; font-weight: bold; letter-spacing: .08em; color: #fff; background: #f22000; border-radius: 3px; }
  .jd-latest__title { margin: .4em 0 .2em; font-size: 1.8em; font-weight: bold; }
  .jd-latest__desc { margin: 0 0 1em; color: #6b6b6b; }
  .page__content a.jd-latest__btn { display: inline-block; padding: .6em 1.4em; font-weight: bold; color: #fff; background: #f22000; border-radius: 4px; text-decoration: none; }
  .page__content a.jd-latest__btn:hover { background: #c81b00; color: #fff; }
  .page__content a.jd-ver { display: inline-block; margin: 0 .3em .5em 0; padding: .3em .8em; font-size: .85em; color: #494e52; background: #fff; border: 1px solid #d6d6d6; border-radius: 4px; text-decoration: none; }
  .page__content a.jd-ver:hover { border-color: #f22000; color: #f22000; }
</style>

<div class="jd-latest">
  <span class="jd-latest__label">LATEST</span>
  <div class="jd-latest__title">Keikai {{ jd.latest.version }}</div>
  <p class="jd-latest__desc">The API reference for the current release.</p>
  <a class="jd-latest__btn" href="{{ jd.latest.url }}">Open Javadoc &rarr;</a>
</div>

## Older versions

Use the Javadoc that matches the Keikai version your project uses. When
upgrading, see [From 6 to 7](/dev-ref/From6to7) and
[From 5 to 6](/dev-ref/From5to6).

{% for group in jd.older %}
### Keikai {{ group.major }}

{{ group.note }}

<p>{% for v in group.versions %}<a class="jd-ver" href="{{ jd.base_url }}{{ v }}/">{{ v }}</a>{% endfor %}</p>
{% endfor %}
