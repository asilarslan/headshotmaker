# English UI strings + home page. Only claims visible in the real app screens / App Store listing.
# No invented ratings, quotes, user counts or prices.

HOME = dict(
    name="English", locale="en_US", badge="en-us",
    hubs=dict(use="/headshots/", bg="/backgrounds/", tip="/guides/", crop="/headshot-cropper/", check="/headshot-checklist/"),
    title="Headshot Maker: AI Professional Headshots from a Selfie (LinkedIn & CV)",
    desc=("Turn one selfie into a studio-style professional headshot for LinkedIn, your CV or website. Pick a white, black, "
          "neutral or office background and get the result in seconds on iPhone."),
    nav=dict(use="Headshots for…", bg="Backgrounds", tip="Guides", crop="Free cropper", get="Get the app"),
    eyebrow="AI headshot generator for iPhone and iPad",
    h1="A professional headshot from one selfie.",
    sub=("Upload a casual photo, choose a background and Headshot Maker turns it into a clean, studio-style portrait "
         "for LinkedIn, your resume, your website or your team page. No studio, no appointment."),
    compat="Free to download · in-app purchases · iPhone & iPad (iOS {min_os}+) · no account needed",
    qr="Scan with your phone camera to get the app",
    ba_h2="Same person. One selfie. Four backgrounds.",
    ba_lead="A real example from the app: the casual photo on the left became each of these headshots.",
    before="Before: casual selfie", after="After",
    bgs=dict(neutral="Neutral", white="White", black="Black", office="Office"),
    use_h2="Headshots for every purpose",
    use_lead="Each use has its own rules for framing, background and outfit. Pick yours for a quick guide.",
    bg_h2="Choose your background",
    bg_lead="The background sets the tone: crisp and corporate, dramatic, or approachable. See which fits your field.",
    tools_h2="Free headshot tools",
    crop_h2="Headshot cropper", crop_p="Crop any photo to LinkedIn, CV, passport-style or social sizes in your browser. Nothing is uploaded.",
    crop_btn="Crop a photo",
    check_h2="Is your headshot ready?", check_p="Eight quick questions about light, framing, expression and outfit, with tips to fix what's missing.",
    check_btn="Check my headshot",
    tip_h2="Headshot tips and guides",
    how_h2="How it works",
    steps=[("Add a selfie", "Use a well-lit, front-facing photo where your face is clear. A casual snapshot is fine."),
           ("Pick a background", "White, Black, Neutral, Office and more. Tap Create Headshot."),
           ("Save and share", "Save to Photos or share it straight away. Every result is kept in your Headshot History.")],
    features_h2="What you get",
    features=[("Studio-style results", "Clean lighting, sharp focus and a business look from an everyday photo."),
              ("Background styles", "White, black, neutral grey, office and more to match your industry."),
              ("Business attire", "Your headshot comes out with a polished, professional look."),
              ("History", "All your headshots in one place, with the background and date."),
              ("Save & share", "One tap to save to Photos or send to LinkedIn, email or a colleague."),
              ("No account", "Start right away, no sign-up required.")],
    shots_h2="Inside the app",
    shots_alt=["Headshot Maker home screen with background styles White, Black and Neutral",
               "Result screen: your new headshot with a neutral background, Save to Photos and Share",
               "Headshot History with Office, Black, White and Neutral results"],
    faq_h2="FAQ",
    faq=[("How does Headshot Maker work?", "You add a selfie, choose a background style such as White, Black, Neutral or Office and tap Create Headshot. The AI generates a studio-style professional headshot that you can save or share."),
         ("What kind of photo should I upload?", "A clear, front-facing photo with even light and nothing covering your face works best. It doesn't need to be formal; the example on this page started from a casual snapshot at home."),
         ("Can I use the headshot on LinkedIn and my CV?", "Yes. That's what it's made for. Use the free cropper on this site to get the right square or portrait size."),
         ("Do I need an account?", "No. You can start without signing up."),
         ("Is Headshot Maker free?", "The app is free to download and offers in-app purchases. See the App Store page for current options."),
         ("Is it on Android?", "Not yet. Headshot Maker is on the App Store for iPhone and iPad. The cropper, checklist and guides on this site work on any device.")],
    cta_h2="Upgrade your profile photo today",
    cta_p="One selfie. A professional headshot in seconds.",
    footer_app="App", footer_use="Headshots for", footer_more="Guides", footer_legal="Legal",
    privacy="Privacy Policy", terms="Terms of Use", copyright="Headshot Maker: AI Photo",
    sticky="Create my headshot",
    home="Home", related="More guides", updated="Updated",
    inline_cta="Want this look without a photoshoot? Upload a selfie and get a professional headshot in seconds.",
    back="Back to home",
    example="Real example made with Headshot Maker",
    hub=dict(
        use=("Professional Headshots for LinkedIn, CV, Business & More", "Headshot guides by purpose: LinkedIn, resume and CV, corporate team pages, real estate, healthcare, dating profiles, video calls and more.",
             "Headshots for every purpose", "What works for LinkedIn isn't always right for a CV or a team page. Pick your use."),
        bg=("Headshot Backgrounds: White, Black, Grey or Office?", "Which headshot background should you choose? White, black, neutral grey and office backgrounds compared, with real examples.",
            "Headshot backgrounds", "Real examples from the app, and when to use each one."),
        tip=("Headshot Tips: What to Wear, Lighting, Poses & CV Photo Rules", "Practical headshot guides: what to wear, how to take the perfect selfie for an AI headshot, lighting, expressions and CV photo rules by country.",
             "Headshot guides", "Everything you need for a better professional photo."),
    ),
    crop=dict(
        title="Free Headshot Cropper: LinkedIn, CV & Passport-Style Sizes",
        desc="Crop your photo to the right size for LinkedIn, a CV, passport-style 35×45 or social profiles. Free, in your browser, nothing uploaded.",
        h1="Free headshot cropper",
        intro="Choose a photo, pick a format, drag and zoom to frame your face, then download. Everything happens on your device.",
        pick="Choose a photo", formats="Format", zoom="Zoom", download="Download", guide="Keep your eyes near the upper line and your chin above the lower line.",
        empty="Choose a photo to start", note="Your photo never leaves your device: cropping runs in your browser.",
        presets=[("square", "Square 1:1 (LinkedIn, most profiles)", 1, 1, 800, 800),
                 ("cv", "CV / résumé 3:4", 3, 4, 900, 1200),
                 ("passport", "Passport-style 35×45 mm", 35, 45, 827, 1063),
                 ("portrait", "Portrait 4:5 (Instagram)", 4, 5, 1080, 1350),
                 ("wide", "Banner 4:1 (LinkedIn cover)", 4, 1, 1584, 396)],
        body="""<h2>How to crop a professional headshot</h2>
<ul>
<li><b>Head and shoulders:</b> your face should fill roughly half to two thirds of the frame height, with a little space above your head.</li>
<li><b>Eyes about a third from the top:</b> the upper guide line marks the spot. It feels natural and draws attention to your eyes.</li>
<li><b>Center for profiles:</b> circular profile pictures cut off the corners, so keep your face centered in square crops.</li>
<li><b>Don't over-crop:</b> cutting into the top of your head or your chin looks accidental on most platforms.</li>
</ul>
<h2>About the formats</h2>
<p>Square works for LinkedIn and most profile pictures, which are often shown as a circle. 3:4 portrait is a common shape for CV and résumé photos. The passport-style 35×45 mm crop matches the shape used in many countries, but official passport and ID photos have strict rules (plain background, neutral expression, no editing) so always check your authority's requirements; an AI-generated headshot is not suitable for official documents.</p>""",
        faq=[("Is my photo uploaded?", "No. The cropper uses your browser's canvas; the photo stays on your device and nothing is sent to a server."),
             ("What size is a LinkedIn profile photo?", "LinkedIn uses a square image shown as a circle. A square crop of at least 400×400 pixels works well; this tool exports 800×800."),
             ("Can I use an AI headshot for my passport?", "No. Passport and ID photos must be unedited, recent photos that meet official rules. Use AI headshots for profiles, CVs and websites.")],
    ),
    check=dict(
        title="Headshot Checklist: Is Your Profile Photo Professional?",
        desc="Answer 8 quick questions about your headshot's light, framing, background, expression and outfit. Get a score and specific tips to improve it.",
        h1="Is your headshot ready? 8-point checklist",
        intro="Look at your current profile photo and answer honestly. You'll get a score and the fixes that make the biggest difference.",
        btn="Get my score", result="Your headshot score", yes="Yes", no="No",
        levels=[(8, "Ready to use", "Your photo checks every box. Keep it current: update it when your look changes."),
                (6, "Almost there", "A couple of fixes will make it look much more professional."),
                (0, "Time for a new headshot", "Several basics are missing. A new photo will make a stronger first impression.")],
        qs=[("light", "Is your face evenly lit, without harsh shadows or a dark side?", "Face a window or soft light source; avoid overhead lights and direct sun."),
            ("sharp", "Is the photo sharp and in focus on your eyes?", "Clean the lens, tap to focus on your eyes and hold the phone steady."),
            ("frame", "Is it a head-and-shoulders shot, with your face filling a good part of the frame?", "Crop to head and shoulders; use the free cropper."),
            ("eyes", "Are you looking at the camera?", "Look into the lens, not the screen."),
            ("smile", "Do you look approachable and relaxed?", "A slight, natural smile works for most fields. Relax your shoulders and breathe out before the shot."),
            ("bg", "Is the background plain or softly blurred, without clutter?", "Use a plain wall or let the AI replace the background with white, grey, black or office."),
            ("outfit", "Are you dressed the way you would for an important meeting in your field?", "Solid colors, no busy patterns or logos."),
            ("recent", "Is the photo from the last two years and does it look like you today?", "People should recognise you when they meet you.")],
        body="""<h2>Why these eight points?</h2>
<p>Recruiters, clients and colleagues decide quickly. A sharp, well-lit photo where you look at the camera with a relaxed expression reads as confident and trustworthy. Clutter, shadows and old photos distract from you.</p>
<h2>The fastest fixes</h2>
<ol class="checks">
<li><b>Light:</b> stand facing a window during the day.</li>
<li><b>Framing:</b> camera at eye level, head and shoulders in the frame.</li>
<li><b>Background:</b> a plain wall, or replace it with a clean studio background.</li>
<li><b>Expression:</b> take a burst of photos and pick the one where your eyes smile too.</li>
</ol>""",
        faq=[("What makes a headshot look professional?", "Even light, sharp focus on the eyes, head-and-shoulders framing, a clean background, eye contact and appropriate clothing."),
             ("How often should I update my headshot?", "When your appearance changes noticeably, or roughly every two to three years."),
             ("Is my answer data saved?", "No. The checklist runs in your browser and nothing is stored or sent.")],
    ),
    disclaimer="Tips are general guidance. Requirements for official photos (passport, ID, visas) are set by the authorities; AI-generated images are not accepted for them.",
    not_found=("Page not found", "This page doesn't exist. Try the headshot guides or the free cropper."),
)
