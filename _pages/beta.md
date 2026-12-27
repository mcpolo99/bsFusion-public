---
title: Beta testing
permalink: /beta/
classes:
  - beta-page
---

{% assign licensor = site.data.legal.licensor %}
{% assign product = site.data.legal.product %}
{% assign support_email = site.data.legal.support_email %}
{% assign links = site.data.legal.links %}
{% assign law = site.data.legal.law %}
{% assign terms = site.data.tester-terms.terms %}

Test bsFusion before its public release, on your own Biesse machine. The beta is bought in our shop, with regular updates; the shop shows its billing periods and their prices.

<p><a class="btn btn--primary" href="{{ site.shop_url }}">Buy / manage subscription</a></p>

## How it works

1. Read the tester agreement below.
2. In the [shop]({{ site.shop_url }}), sign in and request access, then buy a billing period.
3. Install bsFusion: the installer shows the tester agreement, and you accept it there, on behalf of your company.
4. Sign in with your Autodesk account in bsFusion to activate your license.

For business customers only. A beta build is pre-release: not finished, not for production use.
{: .notice--warning}

## Tester agreement

<div class="beta-agreement">
{% capture tester_agreement %}{% include tester-agreement.md %}{% endcapture %}
{{ tester_agreement | markdownify }}
</div>
