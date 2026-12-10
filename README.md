# Mina Play Lab — public browser edition

A static learning website with vocabulary, spelling, science, social studies, creative activities, and curriculum resource indexes.

Open `index.html` over HTTP/HTTPS. No server installation or account is needed. Vocabulary edits are stored in IndexedDB. Game and spelling progress use browser storage. Each browser has independent data; clearing website data removes it. Use the Backups page to transfer or preserve data. Personal home-server records, credentials, uploads, and database files are not included.

External fonts, Tailwind CSS, and dictionary lookups depend on third-party services and internet access. Device speech depends on browser support.

## Build and preview

Requires Python 3; no third-party packages or backend are needed.

```sh
python scripts/build.py
python -m http.server 8000 --directory dist
```

Open `http://localhost:8000`. The build copies an explicit selection of public assets into `dist/`; Git metadata, developer documentation, and scripts are not published.

## Deploy to Cloudflare Pages from GitHub

1. Sign in to Cloudflare and open **Workers & Pages**. Choose the option to create a **Pages** project and import an existing Git repository. Interface wording may vary.
2. Authorize Cloudflare to access only the intended repository: `cppiod/minaplaylab-public`.
3. Select production branch `main`, framework preset **None**, build command `python3 scripts/build.py`, and build output directory `dist`. Leave the root directory at the repository root.
4. Deploy and test the returned `pages.dev` address, including games, quizzes, and browser backups.
5. Add a custom domain through the project's custom-domain settings when ready. Follow Cloudflare's displayed DNS instructions for that domain.

Cloudflare builds the committed GitHub version. Local changes must be committed and pushed before they can appear in a deployment. Subsequent pushes to `main` trigger deployment automatically when Git integration is enabled.

The existing repository is public; publishing a site does not require making source code public. Changing repository visibility is a separate owner decision.

## Before advertising

No advertising or analytics integration is added by this hosting preparation. Before applying for AdSense, review educational accuracy and content rights, prepare accurate privacy and contact information, and configure Google's current requirements for child-directed content and the regions served. External resource indexes should support substantial original learning content. Hosting readiness does not establish AdSense eligibility or guarantee approval.

The self-hosted family app is maintained separately. This repository contains only the selected public browser edition and has no family account system or shared database.

## Curriculum indexes

- [Core Knowledge Science, Grades 1–5](curriculum/core-knowledge-science.html): 42 entries with official unit, ZIP, and PDF links.
- [Teacher Resource Cabin playlists](curriculum/teacher-resource-cabin.html): 43 playlists with grade, subject, and topic filters.

Both indexes were compiled on 26 November 2026. Curriculum downloads remain hosted by the original publishers.

- [Art of Problem Solving math index](curriculum/art-of-problem-solving.html): 76 playlists and YouTube courses grouped by track and chapter.

- [Homeschool Pop curriculum index](curriculum/homeschool-pop.html): 754 public playlists and courses with title search, subject tags, and grade filters.

- [ReadWorks NGSS science reading index](curriculum/readworks-ngss.html): 324 passage placements across 49 NGSS standard groups, with grade and science-area filters. Compiled 27 November 2026.
