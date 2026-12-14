# Setup (Wk 1-2)

Team charter, repo setup and working agreements.

## Deliverables (GitHub issues)

- [ ] #1 Team charter: roles, channel, meeting time, repo link
- [ ] #2 Agree working rules: issue → branch → PR → review
- [ ] #3 Resolve SRS §6.2 open questions with the lecturer
- [ ] #4 Set up local dev environment for everyone

Put this milestone's documents, data and scripts in this folder.
Every submission includes the handbook §9 AI-use statement.

## Project tracker script

[`setup_tracker.py`](setup_tracker.py) created this repo's labels, milestones and issues from the
handbook and SRS v3.0. It is safe to re-run: it skips anything that exists and assigns issues to
teammates who have since accepted their repo invitation.

```sh
python setup_tracker.py   # needs the GitHub CLI (gh), logged in with access to the repo
```

The SRS queue features (FR-09 to FR-20) have no milestone yet and carry the
`needs-lecturer-approval` label until #3 is resolved.
