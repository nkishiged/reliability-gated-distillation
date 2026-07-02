# Preparing the double-anonymous review mirror

IEEE TAI review is double-anonymous. The public GitHub repo must NOT be linked
in the submission. Publish an anonymized mirror and cite that instead.

## Steps
1. Push this repo to a PRIVATE GitHub repository.
2. Copy `.identity_patterns.example` to `.identity_patterns` and fill in your
   name, email, institution, and GitHub username (that file is gitignored).
3. Run `make anonymize-check` (or `bash scripts/anonymize_check.sh`) and fix any
   matches — in files AND in commit author metadata.
4. Create the anonymized mirror at https://anonymous.4open.science pointing at
   your repo; copy the generated `/r/<id>` URL.
5. Paste that URL into the paper's Data & Code Availability section
   (already scaffolded in paper/TAI_template.tex).

## What leaks identity (check all)
- Names / emails / institution in README, LICENSE, CITATION.cff, or code.
- Git commit author name/email (`git log`). For a clean history:
  `git checkout --orphan clean && git add -A && git commit -m "anonymized release"`.
- Absolute paths containing your username (e.g. /home/<user>/...).
- Hard-coded server names, internal URLs, or dataset paths tied to you.
- Acknowledgments / funding lines (remove for review; restore on acceptance).

## On acceptance
Make the repo public, add author metadata + LICENSE copyright names, fill
CITATION.cff with the final DOI, and swap the anonymized URL for the public one.
