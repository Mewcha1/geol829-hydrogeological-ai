# Geol 829: Artificial Intelligence and Machine Learning in Water Resources Studies

An instructor-review-ready Jupyter Book for the PhD in Hydrogeology at Mekelle University. Eight syllabus-aligned chapters, reproducible notebooks, assignments, reference links, and a capstone rubric. Teaching examples use explicitly synthetic data, with real-data acquisition resources in the appendix.

## Publish on GitHub Pages

1. Create a new public repository (for example `geol829-hydrogeological-ai`) on GitHub. Upload **the contents** of this directory, including the hidden `.github/workflows/deploy.yml`, to the `main` branch. Do not upload a nested parent folder.
2. Edit `_config.yml`: replace `OWNER/REPOSITORY` with your GitHub owner/repository (the deployment workflow also replaces it automatically). Adjust `author` to the instructor-approved attribution.
3. In the repository, open **Settings > Pages > Build and deployment > Source > GitHub Actions**.
4. In **Actions**, select `Build and deploy course`, then `Run workflow` if the initial push did not deploy. When successful, open the Pages URL displayed in Settings. Typical address: `https://OWNER.github.io/REPOSITORY/`.
5. Check navigation and notebook launch links. Binder/Colab require independent compute and may have limits; GitHub Pages only hosts the static rendered book.

## Build locally

This project targets Jupyter Book 1.x (the Sphinx-based style similar to the supplied example), not Jupyter Book 2. From the repository root:

```bash
python -m pip install 'jupyter-book>=1.0,<2'
jupyter-book build . --all
python -m http.server 8000 --directory _build/html
```

Visit http://localhost:8000. Notebook outputs are precomputed; building the book does not execute them or require ML packages. To rerun the labs, install `requirements.txt`, then use JupyterLab. You may also run `python verify_notebooks.py` to execute all notebooks and save outputs (requires full dependencies and a Python kernel).

## Review before publication

Confirm syllabus approval, instructor name, attribution, dataset permissions and any institutional accessibility requirements. This repository does not include third-party textbook PDFs or copied journal figures. Original lecture content and code are drafts for instructor review; choose an appropriate open license before making the course public. References link to official pages or DOI landing pages, which may require institutional access. No real field data are bundled.


## Expanded second edition

Eight chapter overviews and 74 separate, syllabus-numbered lesson pages with topic-level references, original worked illustrations and exercises. Existing practical notebooks and saved outputs are retained.
