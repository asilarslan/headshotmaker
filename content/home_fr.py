# Textes de l'interface en français + page d'accueil. Uniquement ce qui est visible dans l'app réelle / la fiche App Store.
# Aucune note, citation, nombre d'utilisateurs ou prix inventé.

HOME = dict(
    name="Français", locale="fr_FR", badge="fr-fr",
    hubs=dict(use="/fr/usages/", bg="/fr/fonds/", tip="/fr/guides/", crop="/fr/recadrer-photo/", check="/fr/test-photo-pro/"),
    title="Headshot Maker : photo professionnelle IA depuis un selfie",
    desc=("Transformez un simple selfie en photo professionnelle de style studio pour LinkedIn, votre CV ou votre site. "
          "Fond blanc, noir, neutre ou bureau, directement sur iPhone."),
    nav=dict(use="Photos pour…", bg="Fonds", tip="Guides", crop="Recadrage gratuit", get="Télécharger l'app"),
    eyebrow="Générateur de photos professionnelles IA pour iPhone et iPad",
    h1="Une photo professionnelle à partir d'un seul selfie.",
    sub=("Importez une photo du quotidien, choisissez un fond et Headshot Maker en fait un portrait net, façon studio, "
         "pour LinkedIn, votre CV, votre site ou la page équipe de votre entreprise. Sans studio, sans rendez-vous."),
    compat="Téléchargement gratuit · achats intégrés · iPhone et iPad (iOS {min_os}+) · sans compte · app en anglais",
    qr="Scannez avec l'appareil photo de votre téléphone pour obtenir l'app",
    ba_h2="La même personne. Un selfie. Quatre fonds.",
    ba_lead="Un exemple réel tiré de l'app : la photo prise à la maison, à gauche, est devenue chacun de ces portraits.",
    before="Avant : selfie du quotidien", after="Après",
    bgs=dict(neutral="Neutre", white="Blanc", black="Noir", office="Bureau"),
    use_h2="Une photo professionnelle pour chaque usage",
    use_lead="Chaque usage a ses règles de cadrage, de fond et de tenue. Choisissez le vôtre pour un guide rapide.",
    bg_h2="Choisissez votre fond",
    bg_lead="Le fond donne le ton : sobre et corporate, élégant et contrasté, ou chaleureux. Voyez lequel convient à votre métier.",
    tools_h2="Outils gratuits",
    crop_h2="Recadrer une photo", crop_p="Recadrez n'importe quelle photo au format LinkedIn, CV, identité ou réseaux sociaux, dans votre navigateur. Rien n'est envoyé.",
    crop_btn="Recadrer une photo",
    check_h2="Votre photo est-elle prête ?", check_p="Huit questions rapides sur la lumière, le cadrage, l'expression et la tenue, avec des conseils pour corriger ce qui manque.",
    check_btn="Tester ma photo",
    tip_h2="Conseils et guides photo",
    how_h2="Comment ça marche",
    steps=[("Ajoutez un selfie", "Une photo de face, bien éclairée, où votre visage est net. Un cliché pris sur le vif suffit."),
           ("Choisissez un fond", "White, Black, Neutral, Office et d'autres. Touchez « Create Headshot »."),
           ("Enregistrez et partagez", "Enregistrez dans Photos ou partagez aussitôt. Chaque résultat reste dans votre « Headshot History ».")],
    features_h2="Ce que vous obtenez",
    features=[("Rendu façon studio", "Lumière propre, netteté sur le visage et allure professionnelle à partir d'une photo ordinaire."),
              ("Styles de fond", "Blanc, noir, gris neutre, bureau et d'autres, selon votre secteur."),
              ("Tenue professionnelle", "Votre portrait ressort avec une tenue soignée de type business."),
              ("Historique", "Tous vos portraits au même endroit, avec le fond choisi et la date."),
              ("Enregistrer et partager", "Un geste pour enregistrer dans Photos ou envoyer sur LinkedIn, par e-mail ou à un collègue."),
              ("Sans compte", "Commencez tout de suite, sans inscription.")],
    shots_h2="Dans l'app",
    shots_alt=["Écran d'accueil de Headshot Maker avec les styles de fond White, Black et Neutral",
               "Écran de résultat : nouveau portrait sur fond neutre, avec Save to Photos et Share",
               "Headshot History avec des résultats Office, Black, White et Neutral"],
    faq_h2="Questions fréquentes",
    faq=[("Comment fonctionne Headshot Maker ?", "Vous ajoutez un selfie, choisissez un style de fond comme White, Black, Neutral ou Office, puis touchez « Create Headshot ». L'IA génère une photo professionnelle façon studio que vous pouvez enregistrer ou partager."),
         ("Quelle photo dois-je importer ?", "Une photo nette, de face, avec une lumière homogène et rien qui cache le visage. Inutile qu'elle soit formelle : l'exemple de cette page part d'un cliché pris à la maison."),
         ("Puis-je utiliser la photo sur LinkedIn et sur mon CV ?", "Oui, c'est fait pour ça. Utilisez l'outil de recadrage gratuit de ce site pour obtenir le bon format carré ou portrait."),
         ("Puis-je l'utiliser pour une photo d'identité ou un passeport ?", "Non. Une photo d'identité conforme doit être récente, non retouchée et respecter les normes officielles. Une image générée par IA n'est pas acceptée pour un passeport ou une carte d'identité."),
         ("Faut-il créer un compte ?", "Non. Vous pouvez commencer sans inscription."),
         ("Headshot Maker est-il gratuit ?", "L'app est gratuite au téléchargement et propose des achats intégrés. Consultez la page App Store pour les options actuelles."),
         ("L'app est-elle en français ?", "L'interface de l'app est en anglais, mais elle se résume à quelques boutons : choisir une photo, un fond, puis « Create Headshot »."),
         ("Existe-t-il une version Android ?", "Pas encore. Headshot Maker est disponible sur l'App Store pour iPhone et iPad. L'outil de recadrage, le test et les guides de ce site fonctionnent sur tous les appareils.")],
    cta_h2="Améliorez votre photo de profil dès aujourd'hui",
    cta_p="Un selfie. Une photo professionnelle en quelques instants.",
    footer_app="App", footer_use="Photos pour", footer_more="Guides", footer_legal="Mentions",
    privacy="Politique de confidentialité", terms="Conditions d'utilisation", copyright="Headshot Maker: AI Photo",
    sticky="Créer ma photo pro",
    home="Accueil", related="Autres guides", updated="Mis à jour",
    inline_cta="Envie de ce rendu sans séance photo ? Importez un selfie et obtenez une photo professionnelle en quelques instants.",
    back="Retour à l'accueil",
    example="Exemple réel créé avec Headshot Maker",
    hub=dict(
        use=("Photo professionnelle pour LinkedIn, CV, entreprise et plus", "Guides photo par usage : profil LinkedIn, photo de CV, page équipe, immobilier, santé, site de rencontre, visioconférence et bien plus.",
             "Une photo professionnelle pour chaque usage", "Ce qui marche sur LinkedIn ne convient pas toujours à un CV ou à une page équipe. Choisissez votre usage."),
        bg=("Fond de photo professionnelle : blanc, noir, gris ou bureau ?", "Quel fond choisir pour une photo professionnelle ? Fonds blanc, noir, gris neutre et bureau comparés, avec des exemples réels.",
            "Fonds de photo professionnelle", "Des exemples réels tirés de l'app, et quand utiliser chacun."),
        tip=("Conseils photo pro : tenue, lumière, poses et photo de CV", "Guides pratiques : comment s'habiller, réussir son selfie pour une photo IA, la lumière, les expressions et les usages de la photo de CV selon les pays.",
             "Guides et conseils", "Tout ce qu'il faut pour une meilleure photo professionnelle."),
    ),
    crop=dict(
        title="Recadrer une photo gratuitement : LinkedIn, CV, identité",
        desc="Recadrez votre photo au bon format pour LinkedIn, un CV, le format identité 35×45 mm ou les réseaux sociaux. Gratuit, dans le navigateur, sans envoi.",
        h1="Outil gratuit pour recadrer une photo",
        intro="Choisissez une photo, un format, faites glisser et zoomez pour cadrer votre visage, puis téléchargez. Tout se passe sur votre appareil.",
        pick="Choisir une photo", formats="Format", zoom="Zoom", download="Télécharger", guide="Gardez les yeux près de la ligne du haut et le menton au-dessus de la ligne du bas.",
        empty="Choisissez une photo pour commencer", note="Votre photo ne quitte jamais votre appareil : le recadrage se fait dans votre navigateur.",
        presets=[("square", "Carré 1:1 (LinkedIn, la plupart des profils)", 1, 1, 800, 800),
                 ("cv", "Photo de CV 3:4", 3, 4, 900, 1200),
                 ("passport", "Format identité 35×45 mm", 35, 45, 827, 1063),
                 ("portrait", "Portrait 4:5 (Instagram)", 4, 5, 1080, 1350),
                 ("wide", "Bannière 4:1 (couverture LinkedIn)", 4, 1, 1584, 396)],
        body="""<h2>Comment recadrer une photo professionnelle</h2>
<ul>
<li><b>Tête et épaules :</b> le visage doit occuper environ la moitié aux deux tiers de la hauteur du cadre, avec un peu d'espace au-dessus de la tête.</li>
<li><b>Les yeux au tiers supérieur :</b> la ligne du haut indique l'emplacement. C'est naturel et cela attire le regard vers vos yeux.</li>
<li><b>Centré pour les profils :</b> les photos de profil rondes coupent les angles, gardez donc le visage bien centré dans un recadrage carré.</li>
<li><b>Ne coupez pas trop :</b> rogner le haut du crâne ou le menton donne une impression d'accident sur la plupart des plateformes.</li>
</ul>
<h2>À propos des formats</h2>
<p>Le carré convient à LinkedIn et à la plupart des photos de profil, souvent affichées en cercle. Le portrait 3:4 est une forme courante pour la photo de CV. Le recadrage 35×45 mm reprend la forme de la photo d'identité utilisée dans de nombreux pays, mais une photo d'identité conforme (passeport, carte d'identité, titre de séjour) obéit à des règles strictes : fond uni, expression neutre, aucune retouche. Vérifiez toujours les exigences de l'administration ; une photo générée par IA n'est pas valable pour un document officiel.</p>""",
        faq=[("Ma photo est-elle envoyée sur un serveur ?", "Non. L'outil utilise le canvas de votre navigateur : la photo reste sur votre appareil et rien n'est transmis."),
             ("Quelle taille pour une photo de profil LinkedIn ?", "LinkedIn utilise une image carrée affichée en cercle. Un carré d'au moins 400×400 pixels convient bien ; cet outil exporte en 800×800."),
             ("Puis-je utiliser une photo IA pour mon passeport ou ma carte d'identité ?", "Non. Les photos d'identité doivent être récentes, non retouchées et conformes aux normes officielles. Réservez les photos IA aux profils, CV et sites web.")],
    ),
    check=dict(
        title="Test photo pro : votre photo de profil est-elle professionnelle ?",
        desc="Répondez à 8 questions rapides sur la lumière, le cadrage, le fond, l'expression et la tenue de votre photo. Obtenez un score et des conseils précis.",
        h1="Votre photo est-elle prête ? Le test en 8 points",
        intro="Regardez votre photo de profil actuelle et répondez honnêtement. Vous obtiendrez un score et les corrections qui font la plus grande différence.",
        btn="Voir mon score", result="Score de votre photo", yes="Oui", no="Non",
        levels=[(8, "Prête à l'emploi", "Votre photo coche toutes les cases. Gardez-la à jour : changez-la quand votre apparence évolue."),
                (6, "Presque parfaite", "Deux ou trois corrections suffiront à la rendre nettement plus professionnelle."),
                (0, "Il est temps d'en changer", "Plusieurs bases manquent. Une nouvelle photo fera une bien meilleure première impression.")],
        qs=[("light", "Votre visage est-il éclairé de façon homogène, sans ombres dures ni côté sombre ?", "Placez-vous face à une fenêtre ou à une lumière douce ; évitez le plafonnier et le soleil direct."),
            ("sharp", "La photo est-elle nette, avec la mise au point sur les yeux ?", "Nettoyez l'objectif, touchez l'écran sur vos yeux pour faire la mise au point et tenez le téléphone stable."),
            ("frame", "Est-ce un cadrage tête et épaules, où le visage occupe une bonne partie de l'image ?", "Recadrez en tête et épaules avec l'outil de recadrage gratuit."),
            ("eyes", "Regardez-vous l'objectif ?", "Regardez l'objectif, pas l'écran."),
            ("smile", "Avez-vous l'air accessible et détendu ?", "Un léger sourire naturel convient à la plupart des métiers. Relâchez les épaules et expirez juste avant la prise."),
            ("bg", "Le fond est-il uni ou légèrement flou, sans désordre ?", "Utilisez un mur uni ou laissez l'IA remplacer le fond par du blanc, du gris, du noir ou un bureau."),
            ("outfit", "Êtes-vous habillé comme pour un rendez-vous important dans votre domaine ?", "Couleurs unies, pas de motifs chargés ni de logos."),
            ("recent", "La photo date-t-elle de moins de deux ans et vous ressemble-t-elle aujourd'hui ?", "On doit vous reconnaître quand on vous rencontre.")],
        body="""<h2>Pourquoi ces huit points ?</h2>
<p>Recruteurs, clients et collègues se font une idée très vite. Une photo nette et bien éclairée, où vous regardez l'objectif avec une expression détendue, inspire confiance. Le désordre, les ombres et les photos datées détournent l'attention de vous.</p>
<h2>Les corrections les plus rapides</h2>
<ol class="checks">
<li><b>Lumière :</b> placez-vous face à une fenêtre en journée.</li>
<li><b>Cadrage :</b> téléphone à hauteur des yeux, tête et épaules dans le cadre.</li>
<li><b>Fond :</b> un mur uni, ou remplacez-le par un fond studio propre.</li>
<li><b>Expression :</b> prenez une rafale et gardez celle où vos yeux sourient aussi.</li>
</ol>""",
        faq=[("Qu'est-ce qui rend une photo vraiment professionnelle ?", "Une lumière homogène, des yeux nets, un cadrage tête et épaules, un fond propre, un regard vers l'objectif et une tenue adaptée."),
             ("À quelle fréquence changer de photo professionnelle ?", "Dès que votre apparence change nettement, ou environ tous les deux à trois ans."),
             ("Mes réponses sont-elles enregistrées ?", "Non. Le test fonctionne dans votre navigateur et rien n'est stocké ni envoyé.")],
    ),
    disclaimer="Ces conseils sont indicatifs. Les exigences des photos officielles (passeport, carte d'identité, visa) sont fixées par les autorités ; les images générées par IA n'y sont pas acceptées.",
    not_found=("Page introuvable", "Cette page n'existe pas. Essayez les guides photo ou l'outil de recadrage gratuit."),
)
