# Submission to Claude Skills Hub

Draft submission content for [claudeskills.info](https://claudeskills.info). Their submission process isn't fully documented publicly — the typical flow is: publish the GitHub repo first, then contact the marketplace maintainers via the site's contact page or submit via their GitHub issues. Use the content below when you reach that step.

## Title

**Physics Solver Skills — JEE Main, JEE Advanced, NEET**

## Short description (1–2 lines, for listing cards)

Three exam-tuned Claude Skills for Indian entrance-exam physics teachers. Internet-verified answers with SymPy arithmetic checks, WhatsApp-ready drafts.

## Long description

A three-skill collection for physics teachers preparing students for JEE Main, JEE Advanced, and NEET. Each skill takes a physics problem from a photo, scanned paper, typed question, or forwarded WhatsApp message, searches the internet for existing worked solutions across coaching sites (Byju's, Vedantu, Doubtnut, NEETprep, Allen, Akash, and official answer keys), derives its own independent solution, verifies the arithmetic symbolically with Python / SymPy, and cross-verifies against the internet consensus — iterating up to three times if they disagree. The final answer is staged as a WhatsApp-ready draft in the format students recognize (Concept → Formula → Steps → Answer), awaiting the teacher's approval before sending.

What differentiates this collection from a plain LLM:

1. **Independent SymPy arithmetic check** — catches the silent calculation slips that multi-step physics problems produce.
2. **Internet cross-verification** — pulls consensus across multiple coaching sites before trusting the model's own answer.
3. **Iterate-with-escape-valve** — if three iterations can't reconcile the model with the internet, the skill flags the disagreement rather than silently defaulting to the popular-but-possibly-wrong coaching key.
4. **Exam-tuned** — each of the three skills is shaped around its exam's format (single-correct vs. multi-correct vs. integer type, time budget, typical syllabus weighting).
5. **WhatsApp-first output** — bold headings with asterisks, plain-text math, Unicode Greek. No LaTeX. Students read these on phones.

## Tags / topics

- physics
- education
- india
- jee
- neet
- teaching
- mcq-solver
- whatsapp
- sympy
- verification

## Link

`https://github.com/<your-username>/physics-solver-skills`

## Screenshots (optional, enhances listing)

Suggested captures when you make the submission:

1. A screenshot of the skill triggering on a WhatsApp-forwarded problem.
2. The draft output showing Concept / Formula / Steps / Answer.
3. The benchmark results page (if you want to show the quality bar).

## Author

Axomiya Engineer (or your preferred handle) — contact via GitHub issues on the repo.

## License

MIT

---

## Submission channels to try

- Claude Skills Hub contact form (check <https://claudeskills.info> footer / about page).
- DM the listings curators on the hub's Twitter/X if they have one.
- Open an issue on any "awesome-claude-skills" or "claude-skills-collection" repo on GitHub offering to list it — those are often mirrored on the hub.
- Post to r/Anthropic or the Claude Discord announcing the release.
