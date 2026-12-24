# areum park design

Keep GitHub Pages set to Deploy from a branch, main, / (root). The CNAME is areumparkdesign.com, matching the last confirmed Pages setting. Upload files in place; do not delete the repository or its contents. Replace .github/workflows/workshops.yml at that exact path. Disable the old full-site workflow if a separate copy exists. The new workflow runs manually or every six hours and commits only events.json. The site reads that public JSON directly from the public repository, so the automated commit does not require a Pages rebuild. The EVENTBRITE_TOKEN repository secret remains unchanged. Never expose the token. A failed API request leaves the last successful feed intact.

After the normal Pages deployment, manually run Sync Eventbrite workshop data only and check that events.json is committed on main. No DNS or Pages setting changes are required.
