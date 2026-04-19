# Contributing

Thank you for considering contributing! These skills are built for Indian-entrance-exam physics and get better when people using them in practice report what doesn't work.

## Reporting a problem

Open an issue with:

1. **The physics problem** — text or image.
2. **The exam** — JEE Main / JEE Advanced / NEET / KCET / board.
3. **What the skill produced** — ideally the full draft.
4. **What was wrong** — wrong final answer, wrong method, bad WhatsApp formatting, missing edge case, etc.
5. **What you expected** — the correct answer plus a short reason if available.

Screenshots of the skill's output are more useful than paraphrases — small details matter.

## Pull requests

- **SKILL.md changes**: please explain *why* the change is an improvement, not just *what*. If you're adding pushy triggering language, test it against a few realistic prompts.
- **New reference files**: keep each under ~200 lines. Longer references belong as a separate `references/<topic>.md` that the SKILL.md points to, not inline.
- **Script changes**: `scripts/verify.py` should stay a helper library, not a framework. Small functions, clear docstrings, self-tests at the bottom.
- **Evaluation**: if a change touches SKILL.md, run at least one test case through it to confirm behavior before submitting. The [skill-creator](https://github.com/anthropics/skills/tree/main/skill-creator) workflow supports this.

## Adding a new exam skill

If you want to extend this collection to KCET, CBSE/ISC boards, or another exam:

1. Copy one of the three existing solver folders as a starting template.
2. Tune the SKILL.md description, workflow steps, and "watchouts" section to that exam's quirks.
3. Update the top-level README to link to the new skill.
4. Open a PR.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
