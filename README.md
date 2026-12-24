# Areum Park Design website
Upload the extracted files and assets folder to the repository root. Preserve any existing CNAME file for your custom domain.

## Adding studio notes
Edit studio-notes.html. Copy the article element with class notes-entry and paste it above the existing article. Change the category/date, title and paragraphs. Commit changes to publish. The welcome entry is suggested copy; edit or remove it as desired.

No build step is needed. For commercial use, use hosting that permits your site’s purpose.

Newsletter: the official Buttondown iframe for areumparkdesign is embedded on the homepage and in the popup on every page. Subscribers are managed by Buttondown. Test signup after publishing. Popup appears once per browser tab session after 10 seconds of visible page time. Preserve your existing CNAME file.

Eventbrite: create repository secret EVENTBRITE_TOKEN; upload all files including scripts and .github/workflows/workshops.yml. In Settings > Pages choose GitHub Actions. Run Sync workshops and publish website from Actions. Scheduled runs every six hours. The sync only publishes listed live future events belonging to organizer 122088442348. If the account has no matching events, check the organizer ID and permissions. No token is included in public files. Keep existing custom domain settings unchanged.

Upcoming sold-out workshops remain visible with a SOLD OUT stamp until their start time passes. The stamp uses Eventbrite’s explicit is_sold_out flag, refreshed by the scheduled workflow.
