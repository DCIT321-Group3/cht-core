# DCIT 321 Group 3: ClinicQueue evolution of cht-core

This folder holds our DCIT 321 Software Evolution deliverables. We are evolving
[medic/cht-core](https://github.com/medic/cht-core) 5.3.0 (handbook option B2) into
**ClinicQueue**, as specified in our SRS v3.0.

## How we track work

Everything is tracked in this repository's GitHub Issues:

- **Milestones** match the handbook: Setup, M1 to M8 and Final. Each one's issues are its deliverables.
- **`deliverable`** issues are the handbook items marked for each milestone.
- **`srs:evolution`** issues are ER-01 to ER-14. Each becomes a change request (M3).
- **`srs:feature`** issues are FR-09 to FR-20, the queue module. They are labelled
  `needs-lecturer-approval` until the lecturer accepts the scope (SRS §6.2).
- **`role:*`** labels show which role owns an issue. Owners are also named in each issue.
- **`maint:*`** labels give the maintenance type (corrective, adaptive, perfective, preventive).

Workflow: **issue → branch → pull request (`Closes #n`) → 1 review → merge**, following
cht-core's own conventions (see [`AGENTS.md`](../AGENTS.md)):

- Branch from `master`, named `<issue-number>-short-description` (e.g. `37-deprecation-headers`).
- Commits and PR titles use Conventional Commits with the issue number:
  `feat(#37): send Deprecation and Sunset headers`. Use `fix`, `refactor`, `test`, `docs` or `chore` as fits.
- Run `npm run lint` before committing.

## Milestones

| Milestone | Due | Weight | Folder |
|---|---|---|---|
| Setup: team charter | Wk 2 | n/a | [00-setup](00-setup/) |
| M1 Evolution history analysis | Wk 4 | 10% | [M1-evolution-history](M1-evolution-history/) |
| M2 Maintenance & comprehension report | Wk 5 | 10% | [M2-comprehension](M2-comprehension/) |
| M3 Change requests + impact analysis | Wk 6 | 10% | [M3-change-requests](M3-change-requests/) |
| M4 Configuration management (+ Wk 7 checkpoint talk, 4%) | Wk 7 | 10% | [M4-configuration](M4-configuration/) |
| M5 Technical debt register | Wk 8 | 10% | [M5-technical-debt](M5-technical-debt/) |
| M6 Refactoring | Wk 9 | 10% | [M6-refactoring](M6-refactoring/) |
| M7 Regression suite + CI | Wk 10 | 10% | [M7-regression-ci](M7-regression-ci/) |
| M8 Modernisation | Wk 11 | 5% | [M8-modernisation](M8-modernisation/) |
| Final report + mining dashboard (+ Wk 12 talk, 6%) | Wk 12 | 25% | [final](final/) |

Submit the release tag or commit link on Sakai by **11:59 pm on the Friday** of the due week.

## Team

| Role | Members |
|---|---|
| Team Lead / Product Owner | Konde Ramzy Gbati (ramzyq) |
| Configuration Manager | Queensley Atakli (QueensleyAtakli), Emefa Amoaku (ace-223) |
| Quality & Debt Lead | Winner Dadzie (WinnerDadzie) |
| Test Lead | Gyebi Micheal (Mykel-00), Dennis Abinga (persvrrrr) |
| Modernisation Lead | Bartah Mohammed Arimeyaw (Arimeyaw1), Boame Peter (McCarthy04) |
| Data & Documentation Lead | Edith Essuman (Edith-ess342), Aaron Allotey (aaronallotey14) |

## AI use

Every submission includes the handbook §9 AI-use statement. The tracker (milestones, labels
and issues) and this folder skeleton were set up with Claude (Anthropic) from the handbook
and our SRS; the team reviews and owns every deliverable.
