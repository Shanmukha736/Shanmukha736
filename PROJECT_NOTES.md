# Profile README project

## Setup

1. Create a public repository named exactly `Shanmukha736` (same as your GitHub username).
2. Copy this project's contents into that repository's root.
3. Keep `README.md`, `.github/`, `assets/`, `data/`, and `scripts/` at the repository root.
4. Commit and push. GitHub will render the README from the root `README.md`.

## Generate assets locally

```bash
python -m pip install -r scripts/requirements.txt
python scripts/prep_photo.py
python scripts/make_ascii_svg.py
python scripts/make_info_card.py
python scripts/make_typing_banner.py
```

## Contribution heatmap automation

The workflow runs daily. If the default `GITHUB_TOKEN` cannot query the GraphQL contribution calendar for your account, create a fine-grained personal access token with the minimum required read access, add it as a repository Actions secret named `GH_TOKEN`, and update the workflow's `GH_TOKEN` environment value to `${{ secrets.GH_TOKEN }}`. Never commit a token to the repository.

## Personalize before publishing

- Replace the sample project rows in `README.md` with real projects and repository links.
- Replace LinkedIn and LeetCode placeholder links with your own profile URLs.
- Review the certifications and skill list for accuracy.
