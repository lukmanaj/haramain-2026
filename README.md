# Haramain Prayer Explorer

A standalone Quarto website for exploring the Haramain prayer archive through
27 December 2026. The home page includes a leaderboard, an imam's prayer-type
breakdown, and a filterable recitation table. The charts and filters run in
the browser using the embedded dataset.

## Deploy on GitHub Pages

1. Create a separate GitHub repository named `haramain-quarto` and initialize it
   with a README so its `main` branch exists. GitHub Free supports Pages from a
   public repository. The published app and its embedded archive data will be public.
2. Extract the ZIP and upload its contents to the repository root, including
   `_quarto.yml`, `index.qmd`, `assets/`, and `.github/workflows/deploy.yml`.
   If your file picker hides `.github`, create the file in GitHub using that
   full path and paste in the supplied workflow.
3. Under **Settings → Pages → Source**, select **GitHub Actions**.
4. Under **Actions**, open **Deploy Haramain Quarto site** and run it on
   `main`. Once it succeeds, copy the site URL from **Settings → Pages**.
   The default project URL is `https://YOUR-USERNAME.github.io/haramain-quarto/`.

GitHub Actions installs Quarto and renders the site. Visitors can open it
in Chrome without R, RStudio, or a Shiny server.

## Explore the data

Select a prayer type, mosque and date range to update the leaderboard.
Choose an imam to see their breakdown across prayer types and filter the
recitation table. Each credited imam gets one count for a joint prayer
regardless of how many Quran passages are listed.

## Refresh the archive

Extract the latest Haramain dataset and point the helper at its CSV folder.

    python3 prepare-data.py /path/to/extracted/data

Commit the updated `assets/data.html` to `main` to redeploy. If you have Quarto
installed locally, run `quarto preview` from this directory.

[Haramain Recordings archive](https://haramain.info/library/)
