"""Set up DCIT321-Group3/cht-core as the project tracker.

Creates labels, milestones and issues from the DCIT 321 handbook and the
ClinicQueue SRS v3.0. Safe to re-run: existing labels, milestones and issues
(matched by name/title) are reused, and assignees are (re)applied for anyone
who has since accepted their repo invitation.
"""
import json
import subprocess
import sys

REPO = "DCIT321-Group3/cht-core"

ROLES = {
    "team-lead": ("Team Lead / Product Owner", ["ramzyq"]),
    "config": ("Configuration Manager", ["QueensleyAtakli", "ace-223"]),
    "quality": ("Quality & Debt Lead", ["WinnerDadzie"]),
    "test": ("Test Lead", ["Mykel-00", "persvrrrr"]),
    "modernisation": ("Modernisation Lead", ["Arimeyaw1", "McCarthy04"]),
    "data-docs": ("Data & Documentation Lead", ["Edith-ess342", "aaronallotey14"]),
}

LABELS = [
    ("deliverable", "0E8A16", "Handbook milestone deliverable (commit to /docs)"),
    ("change-request", "B60205", "Change request: needs impact analysis + CCB decision (M3)"),
    ("srs:feature", "1D76DB", "New ClinicQueue feature from SRS 3.2 (FR-09 to FR-20)"),
    ("srs:evolution", "5319E7", "Evolution requirement from SRS 3.3 (ER-01 to ER-14)"),
    ("needs-lecturer-approval", "FBCA04", "Waiting on SRS 6.2: lecturer must accept the queue module scope"),
    ("priority:must", "D93F0B", "MoSCoW: Must"),
    ("priority:should", "F9D0C4", "MoSCoW: Should"),
    ("priority:could", "FEF2C0", "MoSCoW: Could"),
    ("maint:corrective", "C2E0C6", "Maintenance type: corrective"),
    ("maint:adaptive", "C2E0C6", "Maintenance type: adaptive"),
    ("maint:perfective", "C2E0C6", "Maintenance type: perfective"),
    ("maint:preventive", "C2E0C6", "Maintenance type: preventive"),
] + [(f"role:{k}", "BFD4F2", v[0]) for k, v in ROLES.items()]

MILESTONES = [
    ("Setup (Wk 1-2)", "Team charter, repo setup and working agreements."),
    ("M1 Evolution history analysis (Wk 4)", "Session 2. 10% of project mark."),
    ("M2 Maintenance & comprehension report (Wk 5)", "Session 3. 10% of project mark."),
    ("M3 Change requests + impact analysis (Wk 6)", "Session 4. 10% of project mark."),
    ("M4 Configuration management (Wk 7)", "Session 5. 10% of project mark. Week 7 checkpoint presentation (4%)."),
    ("M5 Technical debt register (Wk 8)", "Session 6. 10% of project mark."),
    ("M6 Refactoring (Wk 9)", "Session 7. 10% of project mark."),
    ("M7 Regression suite + CI (Wk 10)", "Session 8. 10% of project mark."),
    ("M8 Modernisation (Wk 11)", "Session 9. 5% of project mark."),
    ("Final: Evolution report + dashboard (Wk 12)", "Session 10. 25% of project mark. Week 12 final presentation (6%)."),
]
MS = {m[0].split(" ")[0]: m[0] for m in MILESTONES}  # "M1" -> full title, "Setup", "Final:"
MS["Final"] = MS.pop("Final:")

SUBMIT = ("**Submit:** commit to `/docs/{folder}/` and post the release tag or commit link on "
          "Sakai by 11:59 pm Friday of the due week.")

# (title, milestone key, roles, labels, body)
DELIVERABLES = [
    ("Team charter: roles, channel, meeting time, repo link", "Setup", ["team-lead"], [],
     "Handbook §2: submit a team charter by Week 2.\n\n- [ ] Roles (all six filled)\n- [ ] Communication channel\n"
     "- [ ] Weekly meeting time\n- [ ] Repository link\n- [ ] Commit as `docs/00-setup/team-charter.md`"),
    ("Agree working rules: issue → branch → PR → review", "Setup", ["team-lead", "config"], [],
     "So every change is traceable (rubric: change management; peer moderation uses Git history).\n\n"
     "- [ ] Every change starts from an issue\n- [ ] Branch names like `123-short-description` (cht-core convention, see AGENTS.md)\n"
     "- [ ] PR links its issue (`Closes #123`) and gets 1 review\n- [ ] Conventional Commits with the issue number: `feat(#123): short description`\n"
     "- [ ] Turn on basic branch protection on `master` early (full evidence is M4)"),
    ("Resolve SRS §6.2 open questions with the lecturer", "Setup", ["team-lead"], [],
     "From the SRS:\n\n- [ ] Does the lecturer accept a clinic-queue module as our main change? (blocks `needs-lecturer-approval` issues)\n"
     "- [ ] Which cht-core place type is a \"clinic\" (e.g. `health_center`)?\n"
     "- [ ] Which SMS gateway for the demo (Africa's Talking sandbox or CHT Gateway), and who manages test credit?\n"
     "- [ ] Which deprecated v1 endpoint do we retire in our major release?\n"
     "- [ ] Confirm cht-core (option B2, CouchDB/Angular) is accepted, since the course stack is MongoDB/MySQL\n"
     "- [ ] Fill in the SRS §6.3 AI-use statement"),
    ("Set up local dev environment for everyone", "Setup", ["modernisation", "test"], [],
     "SRS §2.4: Node.js 22 + CouchDB in Docker, ≥ 8 GB RAM, Windows via WSL2.\n\n"
     "- [ ] Write `docs/00-setup/dev-setup.md` from cht-core's developer docs\n"
     "- [ ] Every member can run the API and existing unit tests locally\n"
     "- [ ] Record the baseline: existing Mocha suites pass (SRS NFR-12)"),

    # M1
    ("M1: Release history across ≥ 6 versions", "M1", ["data-docs"], ["deliverable"],
     "Summarise cht-core's release history (516 tags available).\n\n- [ ] Pick ≥ 6 versions spread across history\n"
     "- [ ] Release dates and headline changes\n" + SUBMIT.format(folder="M1-evolution-history")),
    ("M1: Size and growth metrics across ≥ 6 versions", "M1", ["data-docs", "quality"], ["deliverable"],
     "- [ ] LOC, files, modules, contributors per version (cloc / git)\n- [ ] Growth chart\n"
     "- [ ] Data + script committed for reproducibility\n" + SUBMIT.format(folder="M1-evolution-history")),
    ("M1: Evidence for/against 3 Lehman laws", "M1", ["data-docs", "modernisation"], ["deliverable"],
     "- [ ] Choose 3 laws (e.g. continuing change, increasing complexity, continuing growth)\n"
     "- [ ] Evidence from the metrics for or against each\n" + SUBMIT.format(folder="M1-evolution-history")),
    ("M1: Staged-model position (Bennett & Rajlich)", "M1", ["modernisation"], ["deliverable"],
     "- [ ] Place cht-core in the staged model with justification\n" + SUBMIT.format(folder="M1-evolution-history")),

    # M2
    ("M2: Architecture sketch", "M2", ["modernisation"], ["deliverable"],
     "Start from SRS §2.1 (api, sentinel, webapp, admin, shared-libs, CouchDB).\n\n"
     "- [ ] Component diagram with data flows (incl. SMS gateways, PouchDB sync)\n" + SUBMIT.format(folder="M2-comprehension")),
    ("M2: Metrics baseline (complexity, Maintainability Index)", "M2", ["quality"], ["deliverable"],
     "- [ ] Cyclomatic complexity per module (ESLint complexity / plato)\n- [ ] Maintainability Index\n"
     "- [ ] Focus on modules we plan to change (deprecation.js, transitions, sms controllers)\n" + SUBMIT.format(folder="M2-comprehension")),
    ("M2: Triaged issue backlog classified by maintenance type", "M2", ["team-lead"], ["deliverable"],
     "- [ ] Triage upstream medic/cht-core issues relevant to our scope\n"
     "- [ ] Label each corrective / adaptive / perfective / preventive (`maint:*` labels)\n" + SUBMIT.format(folder="M2-comprehension")),

    # M3
    ("M3: Write 3 change requests (from SRS ER/FR)", "M3", ["team-lead"], ["deliverable", "change-request"],
     "Pick 3 CRs. Suggested: ER-02 deprecation headers, ER-10 fake SMS gateway, ER-08 Act 843 SMS review.\n\n"
     "- [ ] CR document per change using the Session 4 template\n" + SUBMIT.format(folder="M3-change-requests")),
    ("M3: Impact analysis (SIS/EIS) for each CR", "M3", ["modernisation", "quality"], ["deliverable", "change-request"],
     "- [ ] Starting impact set and estimated impact set per CR\n" + SUBMIT.format(folder="M3-change-requests")),
    ("M3: CCB meeting and decisions", "M3", ["team-lead"], ["deliverable"],
     "- [ ] Minutes with approve/reject/defer per CR\n" + SUBMIT.format(folder="M3-change-requests")),
    ("M3: Actual impact set with precision/recall after implementation", "M3", ["quality"], ["deliverable"],
     "- [ ] Compare estimated vs actual impact sets (files changed in the PRs)\n- [ ] Precision, recall (and F1)\n"
     + SUBMIT.format(folder="M3-change-requests")),

    # M4
    ("M4: Branching strategy document", "M4", ["config"], ["deliverable"],
     "- [ ] Chosen model (e.g. GitHub flow) with naming rules\n" + SUBMIT.format(folder="M4-configuration")),
    ("M4: PR template and issue templates", "M4", ["config"], ["deliverable"],
     "- [ ] `.github/PULL_REQUEST_TEMPLATE.md` (linked issue, tests, CR id)\n- [ ] Change request issue template\n"
     + SUBMIT.format(folder="M4-configuration")),
    ("M4: Branch protection on master", "M4", ["config"], ["deliverable"],
     "- [ ] Require PR + 1 approval\n- [ ] Block force-push and deletion\n- [ ] Apply to admins\n"
     "- [ ] Add required CI check once M7 workflow exists (SRS ER-14)\n- [ ] Screenshot as evidence\n"
     + SUBMIT.format(folder="M4-configuration")),
    ("M4: Tagged release with CHANGELOG (SemVer, Conventional Commits)", "M4", ["config"], ["deliverable"],
     "- [ ] Decide our version scheme on top of 5.3.0\n- [ ] CHANGELOG entry\n- [ ] Git tag + GitHub release\n"
     + SUBMIT.format(folder="M4-configuration")),
    ("Week 7 checkpoint presentation (4%)", "M4", ["team-lead"], [],
     "10 min + 5 min Q&A: system overview, M1 findings, M3 CRs and impact analysis, plan.\n\n"
     "- [ ] Slides\n- [ ] Every member presents/answers on their part\n- [ ] Rehearse timing"),

    # M5
    ("M5: SATD mining (TODO/FIXME/HACK)", "M5", ["quality"], ["deliverable"],
     "- [ ] Extract SATD comments\n- [ ] Classify by debt type\n- [ ] Age via `git log -S`\n" + SUBMIT.format(folder="M5-technical-debt")),
    ("M5: Hotspot analysis (commits × complexity)", "M5", ["quality", "data-docs"], ["deliverable"],
     "- [ ] Top files by churn × complexity\n" + SUBMIT.format(folder="M5-technical-debt")),
    ("M5: TD ratio (SonarCloud) and debt register with repayment plan", "M5", ["quality"], ["deliverable"],
     "- [ ] SonarCloud TD ratio and rating\n- [ ] Register with principal and interest\n- [ ] Prioritised repayment plan\n"
     + SUBMIT.format(folder="M5-technical-debt")),

    # M6
    ("M6: Refactoring PR 1 with characterisation tests", "M6", ["quality", "test"], ["deliverable"],
     "Candidate: ER-11 callbacks → async/await in `default_responses.js`.\n\n"
     "- [ ] Characterisation tests first\n- [ ] Named refactorings, one commit each\n- [ ] Before/after metrics\n"
     + SUBMIT.format(folder="M6-refactoring")),
    ("M6: Refactoring PR 2 with characterisation tests", "M6", ["quality", "test"], ["deliverable"],
     "Candidate: ER-11 `conditional_alerts.js`, or the top M5 hotspot.\n\n"
     "- [ ] Characterisation tests first\n- [ ] Named refactorings, one commit each\n- [ ] Before/after metrics\n"
     + SUBMIT.format(folder="M6-refactoring")),

    # M7
    ("M7: Jest regression suite (≥ 70% branch coverage on changed modules)", "M7", ["test"], ["deliverable"],
     "SRS ER-12: in its own folder beside cht-core's Mocha tests.\n\n- [ ] Coverage report\n" + SUBMIT.format(folder="M7-regression-ci")),
    ("M7: Stryker mutation report", "M7", ["test"], ["deliverable"],
     "SRS ER-13.\n\n- [ ] Mutation score on changed modules\n- [ ] Kill notable survivors\n" + SUBMIT.format(folder="M7-regression-ci")),
    ("M7: GitHub Actions workflow (lint + tests on every PR)", "M7", ["test", "config"], ["deliverable"],
     "SRS ER-14.\n\n- [ ] Workflow runs lint, Mocha and Jest\n- [ ] Make it a required check in branch protection\n"
     + SUBMIT.format(folder="M7-regression-ci")),

    # M8
    ("M8: Legacy assessment and 7 Rs choice", "M8", ["modernisation"], ["deliverable"],
     "Candidates: AngularJS 1.8 admin app, callback code, v1 API.\n\n- [ ] Assessment\n- [ ] Justified 7 Rs choice\n"
     + SUBMIT.format(folder="M8-modernisation")),
    ("M8: Strangler / migration plan", "M8", ["modernisation"], ["deliverable"],
     "- [ ] Plan with slices and rollback\n" + SUBMIT.format(folder="M8-modernisation")),
    ("M8: First migrated slice with passing regression tests", "M8", ["modernisation", "test"], ["deliverable"],
     "- [ ] Slice merged\n- [ ] Regression tests green in CI\n" + SUBMIT.format(folder="M8-modernisation")),

    # Final
    ("Final: Evolution report (≤ 15 pages)", "Final", ["data-docs", "team-lead"], ["deliverable"],
     "Rubric: understanding 15%, change management 15%, debt & refactoring 20%, testing & CI 20%, "
     "modernisation & mining 15%, report & professionalism 15%.\n\n- [ ] Draft\n- [ ] AI use disclosed\n"
     + SUBMIT.format(folder="final")),
    ("Final: Repository-mining dashboard", "Final", ["data-docs"], ["deliverable"],
     "- [ ] Hotspots, co-change, bus factor, growth\n" + SUBMIT.format(folder="final")),
    ("Final: Team reflections", "Final", ["team-lead"], ["deliverable"],
     "- [ ] Each member's reflection collected\n" + SUBMIT.format(folder="final")),
    ("Week 12 final presentation (6%)", "Final", ["team-lead"], [],
     "15 min + 5 min Q&A: before/after metrics, debt, tests, modernised slice, dashboard, lessons. Live demo + green CI.\n\n"
     "- [ ] Slides\n- [ ] Live demo rehearsed\n- [ ] Every member answers on their part"),
]

# SRS 3.2 features: (id, text, priority)
FEATURES = [
    ("FR-09", "Check in an existing patient or register a new one and add to today's clinic queue", "must"),
    ("FR-10", "Issue a ticket code per clinic per day (e.g. OPD-024)", "must"),
    ("FR-11", "Prevent more than one active ticket per patient per clinic per day", "must"),
    ("FR-12", "Show each waiting patient's position and estimated wait", "must"),
    ("FR-13", "Clinician calls the next patient with one action", "must"),
    ("FR-14", "Mark a ticket Done, No-show or Skipped (moved back 3 places)", "must"),
    ("FR-15", "Send SMS on ticket created, 3 places from front, and when called (with room)", "must"),
    ("FR-16", "Queue SMS contain only ticket code, clinic, time and room: never a diagnosis", "must"),
    ("FR-17", "Cancel a ticket when the patient replies C", "should"),
    ("FR-18", "Priority tickets for emergencies, older people and pregnant women", "should"),
    ("FR-19", "Daily queue report: served, no-shows, average wait", "should"),
    ("FR-20", "TV display mode showing the ticket now served in each room", "could"),
]

# SRS 3.3 evolution reqs: (id, goal, text, priority, milestone, roles, maint)
EVOLUTION = [
    ("ER-01", "Versioned API", "Serve new queue endpoints only under /api/v2", "must", "M3", ["modernisation"], "perfective"),
    ("ER-02", "Versioned API", "Deprecation middleware sends Deprecation, Sunset and Link headers on deprecated v1 endpoints (e.g. /api/v1/monitoring)", "must", "M3", ["modernisation"], "adaptive"),
    ("ER-03", "Versioned API", "Remove a deprecated v1 endpoint only in a major SemVer release, recorded in the CHANGELOG", "must", "M4", ["config"], "preventive"),
    ("ER-04", "Data migration", "Change stored documents with expand-contract (e.g. normalise patient phone field)", "must", "M8", ["modernisation"], "preventive"),
    ("ER-05", "Data migration", "Reconciliation report: counts and checksums before/after migration, zero lost records", "must", "M8", ["modernisation", "data-docs"], "preventive"),
    ("ER-06", "Data migration", "Each migration step reversible until contract, using api/src/migrations", "should", "M8", ["modernisation"], "preventive"),
    ("ER-07", "Privacy (Act 843)", "Queue SMS templates meet FR-16", "must", "M3", ["quality"], "corrective"),
    ("ER-08", "Privacy (Act 843)", "Review existing SMS reminder templates against Act 843 and document risks", "must", "M3", ["quality", "data-docs"], "corrective"),
    ("ER-09", "Privacy (Act 843)", "Record consent at check-in and purge queue tickets after retention period", "should", "M8", ["modernisation"], "adaptive"),
    ("ER-10", "Testability", "SMS sending behind an interface; tests use a fake gateway", "must", "M7", ["test"], "preventive"),
    ("ER-11", "Testability", "Move callback code we change (default_responses.js, conditional_alerts.js) to async/await, guarded by characterisation tests", "must", "M6", ["quality", "test"], "preventive"),
    ("ER-12", "Testability", "Jest regression suite beside Mocha tests, ≥ 70% branch coverage on changed modules", "must", "M7", ["test"], "preventive"),
    ("ER-13", "Testability", "Stryker mutation testing on changed modules, score reported", "should", "M7", ["test"], "preventive"),
    ("ER-14", "Testability", "GitHub Actions CI runs lint and tests on every PR; merging requires a green build", "must", "M7", ["test", "config"], "preventive"),
]


def gh(args, payload=None):
    cmd = ["gh", "api"] + args
    if payload is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"{' '.join(args)}: {r.stderr.strip() or r.stdout.strip()}")
    return json.loads(r.stdout) if r.stdout.strip() else None


def paged(path):
    return [x for page in (gh(["--paginate", "--slurp", path]) or []) for x in page]


def owners_line(roles):
    parts = []
    for r in roles:
        name, users = ROLES[r]
        parts.append(f"{name} ({', '.join('@' + u for u in users)})")
    return "**Owners:** " + "; ".join(parts)


def main():
    collaborators = {c["login"] for c in paged(f"repos/{REPO}/collaborators?affiliation=all&per_page=100")}
    print("Assignable now:", ", ".join(sorted(collaborators)))

    existing_labels = {l["name"] for l in paged(f"repos/{REPO}/labels?per_page=100")}
    for name, color, desc in LABELS:
        if name not in existing_labels:
            gh(["-X", "POST", f"repos/{REPO}/labels"], {"name": name, "color": color, "description": desc})
            print("label +", name)

    ms_ids = {m["title"]: m["number"] for m in paged(f"repos/{REPO}/milestones?state=all&per_page=100")}
    for title, desc in MILESTONES:
        if title not in ms_ids:
            ms_ids[title] = gh(["-X", "POST", f"repos/{REPO}/milestones"], {"title": title, "description": desc})["number"]
            print("milestone +", title)

    issues = {i["title"]: i for i in paged(f"repos/{REPO}/issues?state=all&per_page=100") if "pull_request" not in i}

    def upsert(title, ms_key, roles, labels, body):
        labels = labels + [f"role:{r}" for r in roles]
        assignees = [u for r in roles for u in ROLES[r][1] if u in collaborators]
        full_body = owners_line(roles) + "\n\n" + body
        milestone = ms_ids[MS[ms_key]] if ms_key else None
        if title in issues:
            num = issues[title]["number"]
            current = {a["login"] for a in issues[title]["assignees"]}
            missing = [a for a in assignees if a not in current]
            if missing:
                gh(["-X", "POST", f"repos/{REPO}/issues/{num}/assignees"], {"assignees": missing})
                print(f"#{num} assigned {missing}")
            return
        payload = {"title": title, "body": full_body, "labels": labels, "assignees": assignees}
        if milestone:
            payload["milestone"] = milestone
        num = gh(["-X", "POST", f"repos/{REPO}/issues"], payload)["number"]
        print(f"issue #{num} + {title}")

    for title, ms_key, roles, labels, body in DELIVERABLES:
        upsert(title, ms_key, roles, labels, body)

    for rid, goal, text, prio, ms_key, roles, maint in EVOLUTION:
        upsert(f"{rid}: {text}", ms_key, roles, ["srs:evolution", f"priority:{prio}", f"maint:{maint}"],
               f"**SRS 3.3 · {goal} · MoSCoW: {prio.title()}**\n\n> {text}\n\n"
               "Each ER becomes a change request (M3) with an impact analysis.\n\n"
               "- [ ] CR + impact analysis written\n- [ ] Implemented in a PR that links this issue\n"
               "- [ ] Tests added / existing tests pass\n- [ ] CHANGELOG entry")

    for rid, text, prio in FEATURES:
        upsert(f"{rid}: {text}", None, ["modernisation", "test"],
               ["srs:feature", f"priority:{prio}", "maint:perfective", "needs-lecturer-approval"],
               f"**SRS 3.2 · New ClinicQueue feature · MoSCoW: {prio.title()}**\n\n> {text}\n\n"
               "On hold until the lecturer accepts the queue module (SRS §6.2). Then assign a milestone.\n\n"
               "- [ ] Design agreed\n- [ ] Implemented in a PR that links this issue\n- [ ] Tests (Jest) added\n"
               "- [ ] Uses cht-core translations (NFR-11) and permissions (NFR-07)")

    print("done")


if __name__ == "__main__":
    sys.exit(main())
