# Content pages for headshotmaker.app (one file per language: content/pages_<lang>.py, list PAGES)

App facts you may use (from the real app screens / App Store listing — nothing else):
- Headshot Maker: AI Photo (iOS, iPhone & iPad). Upload a selfie → choose a background style → "Create Headshot".
- Background styles visible in the app: White, Black, Neutral, Office ("Show All" suggests more; don't name others).
- Result screen: "Your New Headshot", Save to Photos, Share, Create Another Headshot. "Headshot History" keeps results with background name and date.
- The AI output shows the person in business attire (dark blazer, light shirt) with studio lighting.
- No account required. Free to download with in-app purchases. App UI is English.
- DO NOT state prices, ratings, user numbers, accuracy, "trained on", speed in exact seconds, storage/privacy promises, or "Mac".
- AI headshots are NOT valid for passports/ID/visa photos — say so wherever official photos come up.

Every dict:
dict(key="linkedin", kind="use", lang="en", path="/headshots/linkedin-profile-picture/",
     title="<=65 chars, search-friendly, no site name", desc="140-160 chars",
     h1="...", intro="2 sentences, plain text",
     img="after-neutral",   # one of: after-neutral, after-white, after-black, after-office (pick the best fit; bg pages use their own)
     body="""HTML 450-700 words. Use <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>. You may use <ol class="checks"> for step lists
             (each <li><b>Title</b> text</li>) and <div class="table-scroll"><table>...</table></div> for comparisons.
             Practical, specific, no filler; mention the app naturally at most once or twice.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],   # 3-4 real search questions, answers 1-3 sentences
     related=["key", "key", "key"]),                  # 3 other keys from the list below

Paths: EN: kind use → /headshots/<slug>/, bg → /backgrounds/<slug>/, tip → /guides/<slug>/
       DE: /de/anwendungen/<slug>/, /de/hintergruende/<slug>/, /de/ratgeber/<slug>/
       ES: /es/usos/<slug>/, /es/fondos/<slug>/, /es/guias/<slug>/
       FR: /fr/usages/<slug>/, /fr/fonds/<slug>/, /fr/guides/<slug>/
       slug: lowercase ASCII, hyphens, local-language search phrase (DE ae/oe/ue/ss; ES/FR no accents).

Keys (all 22 required, this order):
use: linkedin (LinkedIn profile picture), resume-cv (photo for CV/résumé; note country norms), corporate-team (company/team page
     headshots, consistent look across a team), real-estate (agents/brokers), healthcare (doctors, nurses, therapists),
     dating-profile (natural, not too corporate), business-card, video-call (Zoom/Teams/Slack/Google profile avatars),
     student-graduate (first job, internships, graduation), freelancer-portfolio (websites, Upwork-style profiles, portfolios),
     speaker-author (bio photos for talks, books, press)
bg:  white-background, black-background, neutral-background (grey/neutral), office-background
tip: what-to-wear, selfie-for-ai-headshot (how to take the input selfie: light, angle, no sunglasses, etc.), lighting,
     poses-expressions, ai-vs-photographer (honest pros/cons; no invented prices — speak in general terms),
     cv-photo-by-country (US/UK usually no photo on résumés; Germany/Austria/Switzerland, France, Spain, much of Europe/Latin
     America common; say norms vary and to follow the employer's request), headshot-vs-portrait
