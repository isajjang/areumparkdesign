# areum park design

Keep GitHub Pages set to Deploy from a branch, main, / (root). The CNAME is areumparkdesign.com, matching the last confirmed Pages setting. Upload files in place; do not delete the repository or its contents. Replace .github/workflows/workshops.yml at that exact path. Disable the old full-site workflow if a separate copy exists. The new workflow runs manually or every six hours and commits only events.json. The site reads that public JSON directly from the public repository, so the automated commit does not require a Pages rebuild. The EVENTBRITE_TOKEN repository secret remains unchanged. Never expose the token. A failed API request leaves the last successful feed intact.

After the normal Pages deployment, manually run Sync Eventbrite workshop data only and check that events.json is committed on main. No DNS or Pages setting changes are required.

This package includes four real workshop cards in the HTML and a local events.json snapshot. The live renderer first tries the raw public GitHub feed, then the deployed local snapshot. January 17 is explicitly marked sold out based on the owner confirmation; remove the override in scripts/sync_events.py and workshops.js if seats reopen, and refresh the static snapshot/cards. Other events check event-level availability and ticket class inventory. No live API test was performed.

Instagram: the homepage feed location is prepared. The profile link works immediately; the live feed requires the account-specific provider embed code, inserted at the INSTAGRAM FEED EMBED comment in index.html.
