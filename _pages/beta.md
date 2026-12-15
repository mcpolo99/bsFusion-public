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

Test bsFusion before its public release, on your own Biesse machine. Beta places are limited: Polos AB selects the testers from the applications.

| | Including {{ terms.vat_percent }} % VAT | Excluding VAT |
|---|---|---|
| Beta access with regular updates, per {{ terms.term_days }}-day term | **{% include price-incl-vat.html eur=terms.fee_eur %} EUR** | {{ terms.fee_eur }} EUR |
| Support and setup (remote), per hour | **{% include price-incl-vat.html eur=terms.rate_eur_hour %} EUR** | {{ terms.rate_eur_hour }} EUR |

Swedish VAT applies to customers in Sweden. A business in another EU country with a valid VAT number is invoiced excluding VAT (reverse charge).
{: .notice}

## How it works

1. Read the tester agreement below and accept it, to open the application.
2. Send the application email, filled in.
3. If you are selected, you receive the tester agreement as a PDF to sign, filled with your company's details.
4. Once it is signed and the first term is paid, you receive a personal download link to your own build, and a time for the setup by email.

For business customers only. A beta build is pre-release: not finished, not for production use.
{: .notice--warning}

## Tester agreement

<div class="beta-agreement">
{% capture tester_agreement %}{% include tester-agreement.md %}{% endcapture %}
{{ tester_agreement | markdownify }}
</div>

<label class="beta-accept">
  <input type="checkbox" id="beta-accept-agreement">
  I have read the tester agreement and accept it, on behalf of the company I apply for.
</label>

<div id="beta-application" class="beta-application" hidden>
  <h2>Apply</h2>
  <p>
    <a id="beta-apply-mail" class="btn btn--primary" href="mailto:{{ support_email }}">Open the application email</a>
  </p>
  <p>No email program? Send the text below to <a href="mailto:{{ support_email }}">{{ support_email }}</a>, with the subject <strong id="beta-apply-subject">{{ product }} beta application</strong>.</p>
<pre id="beta-apply-template">Company:
Organization number:
Country:
VAT number (EU, outside Sweden):
Contact name:
Email:
Phone:
Machine (model):
Controller / XNC version:
Autodesk Fusion version:
What I want to test:

I have read and accept the {{ product }} tester agreement ({{ site.url }}/beta/) on behalf of the company above.</pre>
</div>

<script>
  (function () {
    var acceptAgreement = document.getElementById('beta-accept-agreement');
    var application = document.getElementById('beta-application');
    var applyMail = document.getElementById('beta-apply-mail');
    var subject = document.getElementById('beta-apply-subject').textContent;
    var template = document.getElementById('beta-apply-template').textContent;
    applyMail.href += '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(template);
    acceptAgreement.addEventListener('change', function () {
      application.hidden = !acceptAgreement.checked;
    });
  })();
</script>
