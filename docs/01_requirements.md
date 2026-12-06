# Requirements baseline

The full list with stable IDs is in `requirements.csv` (11 FR, 8 NFR, 8 US, 12 AC). This file explains the context around it.

## Target audience

- Teachers and classmates at KBTU who check this TSIS.
- Recruiters and people from companies where I may do my internship in summer 2027.
- Friends and people from my table tennis and sports circles who want to know what I do.

## User goals

- Quickly understand who I am, where I study and what I can build.
- Read the site in Kazakh, Russian or English.
- See my projects and how to contact me without getting private data.

## Scope

A static one-page personal website with eight sections: intro, education, subjects, activities, projects, plans, contact, privacy. Three languages switched on the client side. Hosted on InfinityFree with a free subdomain over HTTPS. Source in a public GitHub repository.

## Constraints

- Deadline: 6 December 2026, 23:59 (UTC+5).
- Free tools only: InfinityFree free hosting and subdomain, no paid vibe-coding subscription.
- The repository is public, so no secrets and no private data in any commit.
- Static hosting only (HTML, CSS, JS); no database is needed.
- I do not speak Kazakh well, so the Kazakh version needs extra checking.

## Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Kazakh translation has mistakes | Misleading text, incomplete requirement | Keep sentences short and simple, ask a Kazakh speaker to read it, list it in known limitations |
| Oversharing personal data | Privacy problem | Classify every item in 02_content_privacy.md before writing content |
| AI invents facts about me | False claims | Write content only from facts I gave, review every sentence |
| HTTPS on InfinityFree is slow to activate | Site check fails | Start hosting setup first, use only relative links and no external assets |
| Very short timeline | Missing deliverables | Small one-page design, no login, no backend |

## Exclusions

- No authentication and no private area (has_auth is false).
- No contact form and no backend, so no stored user data.
- No personal photos, phone number, home address, grades, ENT score or documents.
- No analytics, own cookies or external fonts and scripts (the host adds one security cookie, see 06_deployment.md).

## Backlog and iterations

| Priority | Item | IDs | Iteration |
| --- | --- | --- | --- |
| 1 | Page skeleton with all sections and menu | FR-03, FR-11 | 1 |
| 2 | Language switch kk / ru / en and html lang | FR-01, NFR-07, NFR-08 | 1 |
| 3 | Education, subjects, activities, contact, privacy content | FR-04, FR-05, FR-06, FR-09, FR-10 | 1 |
| 4 | Responsive layout and accessibility basics | NFR-01, NFR-02, NFR-03 | 1 |
| 5 | Projects and plans content | FR-07, FR-08 | 2 |
| 6 | Remember language, CSP, performance and translations file cleanup | FR-02, NFR-04, NFR-05, NFR-06 | 2 |

Iteration 1 is the first AI-generated version. Iteration 2 comes after automated tests, the agentic review and the manual user test. What changed between iterations is recorded in 08_checkpoints.md and 04_testing.md.
