# Working rules

Four rules shape the code, so it runs on any robot and stays understandable for the next students.
Three more keep the repository clean.

> **Status: proposal.** There is no CI yet, so today the lane owner checks these rules in review.
> Setting up CI that checks them automatically is one of the Infra track's first tasks.

## One owner per file

<div class="rule-fig" data-fig="owner"></div>

Every file belongs to one lane, written down in `lanes.yaml`. The lane owner reviews changes to it;
anyone may propose a change by pull request.

**Do:** change `receptionist.py` on a branch and open a pull request.

**Don't:** copy it to `receptionist_<name>.py`. A personal copy is a branch, not a file.

**Why:** one version of every file, and one person who knows it.

## The core is robot-independent

<div class="rule-fig" data-fig="core"></div>

Nothing under `core/` imports ROS or a robot package. Code that talks to a particular robot lives in
that robot's profile. Reviewers check this by hand until CI does it (see below).

**Do:** move the robot through the `Base` interface from `core/interfaces`.

**Don't:** `import rospy` or a robot package such as `hsrb_interface` inside `core/`.

**Why:** the same skills then run on the HSR, in simulation and on the next robot.

## Replacements need a scorecard

<div class="rule-fig" data-fig="score"></div>

A new method replaces an old one when its lane's benchmark rows show it is better, measured on the
same data. The numbers go in the pull request; [Evaluating changes](evaluating-changes.md) says how.

**Do:** run the row's command on `main` and on your branch, with the same data and the same number
of trials, and paste both outputs.

**Don't:** offer three good runs or a demo video as the result.

**Why:** "better" is decided by the numbers, not by who presents it.

## No weakened checks

<div class="rule-fig" data-fig="checks"></div>

A failing or flaky test is reported and fixed at its cause.

**Do:** report it, find out why it fails, and fix that.

**Don't:** skip it, delete it or loosen its limit.

**Why:** a check that is switched off protects nobody.

## Three more

- **No large files in git.** Model weights, maps of real buildings, datasets and audio go to the
  team's storage; the repository holds a download script and a checksum.
- **No personal data in git.** No photos or recordings of people. Faces saved by the robot during a
  run are deleted after the run.
- **Commit as yourself.** Not from the robot's shared account.

## Owners and maintainers

> **Status: proposal.** The maintainers of the main repository decide this. Nothing in this section
> is in force until they agree to it and fill in `lanes.yaml`.

| Role | Who | Does |
|---|---|---|
| Maintainers | the supervisor and one or two senior members | approve changes to these rules, to `lanes.yaml` and to `.github/CODEOWNERS`; hold admin rights on GitHub |
| Lane owner | one person per lane, first in the lane's `owners:` list in `lanes.yaml` | reviews pull requests in the lane; keeps its tests and benchmark rows working |
| Deputy | a second person per lane, second in `owners:` | reviews when the owner is away |
| Everyone | | works on a branch and opens a pull request; never pushes to `main` |

How it runs:

- **Semester start.** The maintainers name an owner and a deputy for every lane in one pull request
  that edits `lanes.yaml`, and update `.github/CODEOWNERS` to match.
- **Reviews.** The owner reviews within three working days. After that, the deputy may approve.
- **Leaving.** An owner who leaves names a successor in a pull request before they go. A lane with
  no owner falls back to the maintainers.
- **Changing a rule.** A pull request to this page, approved by a maintainer. The history of this
  file then shows when and why each rule changed.
- **Checking.** Until there is CI, the owner checks these rules in review. A script that anyone can
  run before a pull request comes next, then CI runs the same script on every pull request.
