# Profile README project

## Setup

1. Create a public repository named exactly `Shanmukh736` (same as your GitHub username).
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
python scripts/update_profile_stats.py
```

The GitHub statistics and language cards are generated as local SVG files, so the README no longer depends on third-party stats image hosts. The initial cards contain placeholders until the workflow runs successfully.

## Contribution heatmap automation

The workflow runs daily and can also be started manually from the Actions tab. It regenerates the local GitHub statistics, language card, and contribution heatmap. If the default `GITHUB_TOKEN` cannot query the GraphQL contribution calendar for your account, create a fine-grained personal access token with the minimum required read access, add it as a repository Actions secret named `GH_TOKEN`, and update the workflow's `GH_TOKEN` environment value to `${{ secrets.GH_TOKEN }}`. Never commit a token to the repository.

## Personalize before publishing

- Replace the sample project rows in `README.md` with real projects and repository links.
- Replace LinkedIn and LeetCode placeholder links with your own profile URLs.
- Review the certifications and skill list for accuracy.


## Profile identity

The profile display name is **Shanmukh**. The main focus areas are **Backend Development** and **AI / Machine Learning**. The repository username remains `Shanmukha736` for GitHub URLs and API calls.
