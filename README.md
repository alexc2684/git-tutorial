# git-workshop — BU-KABlab Practice Repo

This repo is used for the **Git for Scientists** workshop. It contains a
simulated pressure sensor reader with an intentional bug for participants
to find, fix, and submit via a pull request.

---

## For Participants

### Step 1 — Clone this repo

**Mac (Terminal):**
```bash
git clone https://github.com/BU-KABlab/git-workshop
cd git-workshop
```

**Windows (Git Bash):**
```bash
git clone https://github.com/BU-KABlab/git-workshop
cd git-workshop
```

### Step 2 — Run the script and observe the problem

```bash
python instrument_reader.py
```

You should see pressure readings in the thousands of kPa. The sensor
hardware has a full-scale range of 0–40.95 kPa. Something is wrong.

### Step 3 — Find and fix the bug

Open `instrument_reader.py`. Read the comments carefully.
The bug is on a single line. Fix it.

Run the script again. Readings should now be between 0 and 40.95 kPa.

### Step 4 — Create a branch, commit, and open a PR

```bash
git checkout -b yourname/fix-sensor-scale
git add instrument_reader.py
git commit -m "fix: correct sensor scale factor in convert_to_pressure"
git push origin yourname/fix-sensor-scale
```

Then open a pull request on GitHub and fill in the PR template.

---

## For the Workshop Presenter

- The bug is in `instrument_reader.py`, line 64: `return raw_adc` should be
  `return raw_adc * SCALE_FACTOR`
- The corrected file is in `solutions/instrument_reader_fixed.py`
- The PR template is in `.github/PULL_REQUEST_TEMPLATE.md` — GitHub will
  auto-populate this when participants open a pull request

### Setup checklist before the workshop

- [ ] Fork or transfer this repo into the BU-KABlab GitHub organization
- [ ] Confirm all participants have GitHub accounts
- [ ] Confirm all participants have Git installed
  - Mac: `git --version` in Terminal (may prompt to install Xcode CLI tools)
  - Windows: download Git for Windows from https://git-scm.com/download/win
- [ ] Do a test clone yourself to confirm the repo URL works
- [ ] Add participants as collaborators so they can push branches
  (Settings → Collaborators → Add people)

---

## Repo structure

```
git-workshop/
├── instrument_reader.py          # Practice file — has an intentional bug
├── README.md                     # This file
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md  # Auto-fills when a PR is opened
└── solutions/
    └── instrument_reader_fixed.py  # Presenter reference — don't share early
```
