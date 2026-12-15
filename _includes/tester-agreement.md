{%- comment -%}
The tester agreement, the one text: the beta page (_pages/beta.md) shows it, and the parent repo's make_agreements.py
fills it into each tester's signable PDF. Its {{ dotted.path }} placeholders come from _data/legal.yml and
_data/tester-terms.yml; the page assigns them before including this file.
{%- endcomment -%}
## The agreement

**Parties.** This agreement is between {{ licensor.name }} (organization number {{ licensor.org_number }}, {{ licensor.address }}; "{{ licensor.name }}") and the company named at acceptance ("you"), acting through the individual it authorizes to use the build.

**Pre-release.** {{ product }} is given to you as a pre-release build for evaluation and feedback only. It is not finished, may contain errors, and is not for production use.

**License and fee.** {{ licensor.name }} grants you a non-exclusive, non-transferable, revocable license to install and use this build, for evaluation only, on the machine it is installed on, for the {{ terms.term_days }}-day term, against a fee of {{ terms.fee_eur }} EUR for each term (excluding VAT). The fee covers the {{ product }} add-in, its post processor and their regular updates for the term, and nothing else. All rights not granted stay with {{ licensor.name }}.

**Additional work.** Anything beyond the licensed software is not included in the fee and is charged separately at {{ licensor.name }}'s standard rate of {{ terms.rate_eur_hour }} EUR per hour (excluding VAT), agreed in advance. This includes, for example, a 3D machine model made on request, work on your machine or setup, custom development, training, on-site help, and support beyond answering issues through the public support channels.

**Term and renewal.** The term is {{ terms.term_days }} days from the build date. It may be renewed for a further {{ terms.term_days }} days at a time, at {{ terms.fee_eur }} EUR for each new term, by {{ licensor.name }} issuing a new build; a term is not extended, a renewal is a new build. Fees paid are not refunded.

**End on public release.** This license and the tester arrangement end on the earlier of: the end of the {{ terms.term_days }}-day term, and the day {{ product }} is released publicly on the Autodesk App Store. If it is released publicly before your term ends, {{ licensor.name }} will credit the unused part of your tester fee - the whole days remaining in the term, counted as that fraction of {{ terms.fee_eur }} EUR - toward the released product, provided you take the released product up within {{ terms.take_up_days }} days of its release.

**Expiry.** The build expires at the end of its {{ terms.term_days }}-day term. On expiry you must stop using it; after that date the installed add-in stops working (it locks and becomes inert), and the installer removes itself. A short grace of {{ terms.grace_days }} days may apply after the term before the build fully stops working; this is a courtesy only - it does not extend the paid term, the fee, or your obligation to stop using the build when the term ends. You will not change your computer's clock or take any other step to extend or bypass the expiry or the grace.

**Individual build.** The build you receive is identified individually to you (watermarked). You acknowledge this, and that a leaked or shared copy can be traced to you.

**No sharing or redistribution.** You will not copy, share, publish, sell, lend, sublicense or otherwise give the build, its installer or any part of it to anyone else, and you will not make it available to anyone who is not a tester under their own agreement.

**No reverse engineering.** You will not reverse engineer, decompile, disassemble or modify the build, nor remove, bypass or disable its watermark, expiry or any other protection, except where mandatory law expressly permits it.

**Confidentiality.** The build, its features not yet public, and anything {{ licensor.name }} tells you about it in confidence are confidential. You will not disclose them, and you will use them only to evaluate and give feedback. This lasts until {{ licensor.name }} makes the information public.

**Feedback.** Feedback you give about the build (reports, ideas, suggestions) may be used by {{ licensor.name }} freely and without obligation to you, including to improve and sell {{ product }}. You keep no claim over {{ product }} because you gave feedback.

**No confidential data in public.** Report issues as the public support rules say ([issue rules]({{ links.issue_rules }})); never post machine backups, serial numbers or company data in public. Send such files only to {{ support_email }}.

**As is, no warranty.** The build is provided "as is", without any warranty of any kind. Being pre-release, it is more likely than a released product to fail or produce wrong output. {{ licensor.name }} does not warrant that it is fit for your machine, your work or any particular purpose.

**Your responsibility.** You are responsible for deciding whether {{ product }} is suitable for your machine, your work and your needs, and for satisfying yourself that it works for your purpose, before you rely on it. You are responsible for checking everything it produces, and for the safe setup and operation of your machine. {{ product }} is a tool that assists you; the results it produces, and the decision to use them or run them on a machine, are yours.

**Machine safety.** Programs, simulations and machine data produced with the build must be checked by a qualified operator before they run on a machine. Running them is your decision and responsibility.

**Not a safety device.** {{ product }} assists with programming and simulation. It is not a safety system and must not be relied on for safety. Your machine's own safety systems, guards and procedures, and the qualified operator, govern the safe operation of the machine. A simulation or a collision check in {{ product }} does not guarantee that a program is safe.

**The simulation engine is the vendor's.** {{ product }}'s simulation and collision checking run your program on the machine vendor's own simulation engine (for Biesse machines, the XNC controller's own interpreter), which is not developed or controlled by {{ licensor.name }}. {{ product }} displays its results; {{ licensor.name }} does not warrant that engine or its collision results.

**Verify in the vendor's own software.** Regardless of anything {{ product }}'s simulation shows - including a clearance or the absence of a collision - you must independently run and verify every program in the machine vendor's own software, and on the vendor's own simulation, before running it on a machine. If the vendor's software reports a problem, you must not run the program. Your verification in the vendor's own environment is the authoritative check; relying on {{ product }}'s simulation in its place is at your own risk and outside {{ licensor.name }}'s responsibility.

**Your inputs and tool data.** {{ product }} works only on the parameters, tooling, speeds, feeds, geometry and fixtures you supply or select, and does not originate, correct or validate them. All tool data (geometry, dimensions, holders, feeds, speeds) is yours to determine in line with the tool manufacturers' specifications. Any unsuitable input or tool data, and its consequences, are your responsibility.

**No liability.** To the fullest extent permitted by applicable law, {{ licensor.name }} accepts no liability for any loss or damage of any kind arising from your use of, or inability to use, the build, or from anything it produces - that responsibility is yours under this agreement. Nothing in this agreement limits any liability that cannot be limited under applicable law (such as for personal injury, or for gross negligence or intent).

**No indirect loss.** To the fullest extent permitted by applicable law, {{ licensor.name }} is not liable for any indirect or consequential loss, nor for lost profit, lost production or downtime, loss of orders, or loss or corruption of data, however it arises.

**Limit of liability.** To the fullest extent permitted by applicable law, and except for liability that cannot be limited by law, {{ licensor.name }}'s total liability to you under or in connection with this agreement, however it arises, is limited to the fee you paid for the current term.

**Your indemnity.** You will hold {{ licensor.name }} harmless against any claim, loss or cost brought by a third party (including your staff, contractors and customers) arising from your use of {{ product }} or from any program, output or result you make with it or run on a machine, except to the extent it is caused by {{ licensor.name }}'s own fault and cannot be excluded by law.

**Entire agreement.** This agreement is the whole agreement between you and {{ licensor.name }} about the build. You have not relied on any statement, promise or representation outside it.

**Severability.** If any term of this agreement is found invalid or unenforceable, the rest stay in full force, and the invalid term is read down to what is enforceable, keeping its intent as far as the law allows.

**No waiver.** If {{ licensor.name }} does not enforce a term on some occasion, it does not give up the right to enforce it later.

**Force majeure.** Neither party is liable for delay or failure caused by events beyond its reasonable control.

**No assignment.** You may not assign or transfer this agreement or the license to anyone else. {{ licensor.name }} may assign it within a reorganization or sale of its business.

**Legal advice.** Each party has had the opportunity to take its own legal advice on this agreement before accepting it.

**Data.** {{ licensor.name }} collects and keeps only the personal data necessary to provide the tester service - your company and contact details, your license term and build, and the issues you report - for as long as that purpose and any legal obligation require, and handles it as described in its [privacy policy]({{ links.privacy }}).

**Termination.** {{ licensor.name }} will not end a paid, running term early, except if you breach this agreement - for example by sharing or redistributing the build, reverse engineering it, or not paying the fee - in which case the license ends immediately and without refund. {{ licensor.name }} is under no obligation to offer a renewal and may decline to renew at the end of any term. On termination, expiry or non-renewal you must stop using the build and delete all copies.

**Governing law.** This agreement is governed by {{ law.country }} law, and disputes are decided by {{ law.courts }}.

**Acceptance.** This is a signed agreement. It takes effect when both parties have signed it below.
