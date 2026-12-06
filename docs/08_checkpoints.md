# Supervision checkpoints

Honest note: there were no separate supervision meetings with the teacher for this TSIS. The whole project was done on 2026-12-06. The checkpoints below are the points where I stopped, reviewed the result myself against the checkpoint list from the lesson slides, and decided what to change. No teacher feedback was received at any of them.

## 01 Requirements

- Held with the teacher: no.
- Self-review at about 18:25: scope, public / private / omitted table, 8 user stories with 12 Given / When / Then criteria, backlog with 2 iterations (commits `b14fd0c`, `c4998c5`).
- What changed: I removed the ENT score and the red-certificate grade details from the content (grades are forbidden) and kept only "graduated with honours"; I chose the university email as the only contact.

## 02 Design

- Held with the teacher: no.
- Self-review at about 18:27: sitemap, desktop and mobile wireframes, sequence and component diagrams, architecture, multilingual plan (commit `231b81f`).
- What changed: decided on one page with a client-side dictionary (D-01) and no contact form (D-03).

## 03 Prototype

- Held with the teacher: no.
- Self-review at about 18:31: first generated version, repository structure, first test run (commits `c4d66f1`, `df15661`).
- What changed: replaced placeholder GitHub links, found the missing CSP (T-18) and moved it into iteration 2 work.

## 04 Quality

- Held with the teacher: no.
- Self-review at about 18:45: traceability in `tests.csv`, executed tests, defects, agentic review with 10 findings (commits `f5749b3`, `51e86bf`, `94ed429`).
- What changed: iteration 2 - CSP, cookie wording, focus contrast, `?lang=` bug, privacy menu item, mobile header, print, kk/ru wording, two new tests.

## 05 Launch

- Held with the teacher: no.
- Self-review after deployment: public HTTPS URL checked, final evidence, reflection, presentation, `v1.0` tag.
- What changed: added the hosting limitations (security cookie, `?i=1`) to the docs and the known limitations.
