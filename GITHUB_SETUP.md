# Publishing this repo to GitHub

Copy-paste guide. Assumes you have the [GitHub CLI](https://cli.github.com) installed (`brew install gh` on macOS; see site for other platforms) and you're signed in (`gh auth login` once).

## 1. Get the repo onto your computer

If Cowork copied the folder to your computer's selected workspace (the folder you gave it access to), open a terminal there and `cd` into it:

```bash
cd "<your-workspace-folder>/physics-solver-skills-repo"
```

## 2. Initialize git and make the first commit

```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: JEE Main, JEE Advanced, NEET physics solver skills"
```

## 3. Create the GitHub repo and push

Replace `physics-solver-skills` with any name you like:

```bash
gh repo create physics-solver-skills --public \
  --description "Claude Skills for solving JEE Main, JEE Advanced, and NEET physics problems with internet-verified answers" \
  --source . \
  --push
```

That's it — your repo is live at `https://github.com/<your-username>/physics-solver-skills`.

## 4. (Optional) Add topics for discoverability

These help people find the repo on GitHub search:

```bash
gh repo edit --add-topic claude-skills
gh repo edit --add-topic claude-code
gh repo edit --add-topic jee-preparation
gh repo edit --add-topic neet-preparation
gh repo edit --add-topic physics-education
gh repo edit --add-topic anthropic
```

## 5. (Optional) Cut a release so people can download pre-built .skill files

After the repo is live, use the build script to produce the three `.skill` files:

```bash
./build.sh ./dist
```

Then create a release and attach them:

```bash
gh release create v0.1.0 ./dist/*.skill \
  --title "v0.1.0 — first release" \
  --notes "Three Claude Skills: JEE Main, JEE Advanced, NEET physics solvers. Install any .skill file by opening it in Claude Code / Cowork."
```

## 6. Submit to claudeskills.info (next step)

See [SKILLS_HUB_SUBMISSION.md](./SKILLS_HUB_SUBMISSION.md) in this repo for a ready-to-paste submission.

## Troubleshooting

**"fatal: not a git repository"** — you're not inside the repo folder. Run `cd` to get there first.

**"gh: command not found"** — install the GitHub CLI: <https://cli.github.com>.

**"Please authenticate"** — run `gh auth login` once, pick GitHub.com + HTTPS + login with browser.

**".skill files got committed"** — they shouldn't, `.gitignore` excludes them. If you accidentally committed one: `git rm --cached <file>.skill && git commit -m "Untrack build artifact"`.
