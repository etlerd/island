# Visit alerts: one phone alert per visitor, listing everything they did

The site already logs each visit (visit.js). Logging stays switched off until the steps below are done, which needs the site on its own domain and hosting. No cookies, no names, no IP addresses are kept. Each alert gives an approximate location (city, state or region, country) and the network's name (a provider, school or company), both from Cloudflare's lookup of the visitor's connection. Each visit gets a random id that's only used for that visit. Browsers that send Global Privacy Control or Do Not Track are not logged. The site's privacy policy (privacy.html, drafted as a Claude Doc) describes all this, and the help panel links to it once logging is on.

How it works: when a visitor leaves, the page sends one report to a small relay (tracking/worker.js, a free Cloudflare Worker). The relay turns the report into a readable alert and pushes it to your phone through ntfy. If the visitor comes back and does more, a second alert, headed "came back", lists only the new activity.

## Going live

1. **ntfy on your phone.** Install the ntfy app (iOS or Android, free). Subscribe to a new topic with a long random name, for example `island-visits-7f3k9q2m8x`. Anyone who knows the name can read your alerts, so keep it secret.
2. **The relay.** In a free Cloudflare account, go to Workers & Pages, choose Create, then Worker. Name it `island-visits`, open the code editor, paste in all of tracking/worker.js, and deploy.
3. **The relay's settings.** In the Worker, go to Settings, then Variables and secrets, and add:
   - `NTFY_TOPIC` (type Secret): the topic name from step 1
   - `ALLOW_ORIGIN`: the site's own address, such as `https://yourname.com`, with no slash at the end
4. **Switch logging on.** In visit.js, set `TRACK_URL` to the Worker's address with `/v` on the end, for example `https://island-visits.yourname.workers.dev/v`. Upload the site again. The help panel now shows a line saying visits are counted anonymously.
5. **Test it.** Open the site on your phone, tap a few things, then close the tab. An alert should arrive within a few seconds.

Optional: to keep every report for 90 days (for a digest or a dashboard later), create a KV namespace in Cloudflare and bind it to the Worker as `VISITS`.

## Logging something new

In the site's code, add `track('event-id')` where the thing happens, or `track('event-id', detail)` with a short string, number or small object. Use `track.once(...)` to record something only the first time in a visit. It shows up in alerts by its id straight away. To word it better, add a line to `LABELS` in tracking/worker.js and redeploy the Worker.

Events logged now: live (the 3D scene started), still (the device was too slow, so the still picture was shown), menu, card (and which one), help, sound, lights, spin, time (the time slider, and what time was set), ride, rideEnd (how long the ride was, how often the boat ran aground, how far out it went), grill, hotdog, bird (a gull was tapped to see through its eyes), link (every link or email address followed), textPage (the text-only version was opened; it is a separate page, so it arrives as its own alert).

## Limits

- Phones sometimes kill a page without telling it, so a few visits will never send a report.
- A visit shorter than 8 seconds where nothing was tapped sends no alert. Change this with `MIN_SECS` in the Worker's settings.
- Cloudflare's free plan allows 100,000 reports a day. ntfy's free server allows a few hundred alerts a day per address. Beyond that, ntfy's paid plan (or running your own ntfy server) lifts the limit.
