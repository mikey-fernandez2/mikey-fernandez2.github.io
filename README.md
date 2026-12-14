# Michael Fernandez’s website

## Preview on Windows

Open PowerShell in this project folder and run:

```powershell
py -3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

Open [http://127.0.0.1:8765/](http://127.0.0.1:8765/). The pages are already built. Press Ctrl+C in PowerShell to stop the server. If the Python launcher is unavailable, use `python` in place of `py -3` with Python 3.8 or later.

## Make an update

- Edit `content.json` for publications, talks, press, and CV entries. The homepage, publications page, and CV draw on the same entries for papers and talks. Set a publication’s `featured` field to `true` to show it on the homepage.
- Link to the official full text when it is publicly available. For each thesis, put that link first in its `links` entry in `content.json`. The homepage, publications page, and CV use it.
- Add new talks to the talks list. Mark a talk with `"featured": true` to show it on the homepage. The CV includes the full list.
- Edit `templates/home.html` for the bio, research descriptions, and teaching. Edit `docs/assets/site.css` for the design.
- Edit `templates/walking-the-manifold.html` for the gait project. The video and error plot in `docs/assets/` are derived from the course project’s existing renderings. The original course files stay in the MIT project folder.
- Run `py -3 build.py` from the project folder and refresh the browser. The build writes to `docs/`.
- The CV page has a **Print / Save as PDF** button. Turn browser headers and footers off in the print dialog for a clean copy.

At the end of each semester, review the homepage bio, appointment titles, teaching entries, and talks. When a paper goes online, add its DOI and an open full-text link when available. Keep the project source and public files in this folder.

## Publish with GitHub Pages

After reviewing your local changes, double-click **Publish Website.cmd** from the website folder. It runs the PowerShell script to rebuild the site, commit the website files if they changed, and push `main` to GitHub. You can also run it from PowerShell with a custom commit message:

```powershell
.\Publish-Website.ps1 -Message "Update teaching and talks"
```

The [public repository](https://github.com/mikey-fernandez2/mikey-fernandez2.github.io) uses GitHub Pages with **Deploy from a branch**, **main**, and **/docs**. Check the latest build in the repository’s **Actions** tab, then open the [live site](https://mikey-fernandez2.github.io/). [GitHub’s publishing instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

Keep slide decks, working drafts, private CV sources, and unpublished project media outside this public repository. The portrait is from [the MIT Media Lab profile](https://www.media.mit.edu/people/mfernan/overview/), and the demo poster is from the public video linked by [the Media Lab demo page](https://www.media.mit.edu/articles/neural-hand-prosthesis-control-test/).

To set up a second computer, clone the repository, install Git and Python 3, and sign in to GitHub through your usual Git credential helper. If you add a custom domain later, update `site_url` in `content.json` and configure the domain in Pages. [GitHub’s custom-domain guide](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages)
