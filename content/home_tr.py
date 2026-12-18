# Türkçe arayüz metinleri + ana sayfa. Yalnızca gerçek uygulama ekranlarında / App Store sayfasında görünen bilgiler.
# Uydurma puan, yorum, kullanıcı sayısı veya fiyat yok.

HOME = dict(
    name="Türkçe", locale="tr_TR", badge="tr-tr",
    hubs=dict(use="/tr/kullanim/", bg="/tr/arka-planlar/", tip="/tr/rehber/", crop="/tr/fotograf-kirpma/", check="/tr/profil-fotografi-kontrol/"),
    title="Headshot Maker: Selfie'den Yapay Zekâ ile LinkedIn, CV Fotoğrafı",
    desc=("Tek selfie'yi LinkedIn, CV veya web siten için stüdyo tarzı profesyonel fotoğrafa dönüştür. "
          "Beyaz, siyah, nötr ya da ofis fonu seç; iPhone'da saniyeler içinde."),
    nav=dict(use="Kullanım alanları", bg="Arka planlar", tip="Rehberler", crop="Ücretsiz kırpma", get="Uygulamayı indir"),
    eyebrow="iPhone ve iPad için yapay zekâ ile profesyonel fotoğraf",
    h1="Tek bir selfie'den profesyonel profil fotoğrafı.",
    sub=("Gündelik bir fotoğraf yükle, arka planı seç; Headshot Maker onu LinkedIn, CV, web siten veya ekip sayfan için "
         "temiz, stüdyo tarzı bir portreye dönüştürsün. Stüdyo yok, randevu yok."),
    compat="Ücretsiz indir · uygulama içi satın alma · iPhone ve iPad (iOS {min_os}+) · hesap gerekmez · uygulama dili İngilizce",
    qr="Uygulamayı indirmek için telefon kameranla tara",
    ba_h2="Aynı kişi. Tek selfie. Dört arka plan.",
    ba_lead="Uygulamadan gerçek bir örnek: soldaki gündelik fotoğraf bu profesyonel fotoğrafların her birine dönüştü.",
    before="Önce: gündelik selfie", after="Sonra",
    bgs=dict(neutral="Nötr", white="Beyaz", black="Siyah", office="Ofis"),
    use_h2="Her amaca uygun profesyonel fotoğraf",
    use_lead="Her kullanımın kadraj, arka plan ve kıyafet kuralları farklı. Kısa bir rehber için seninkini seç.",
    bg_h2="Arka planını seç",
    bg_lead="Arka plan havayı belirler: net ve kurumsal, çarpıcı ya da samimi. Hangisinin sektörüne uyduğuna bak.",
    tools_h2="Ücretsiz fotoğraf araçları",
    crop_h2="Fotoğraf kırpma aracı", crop_p="Herhangi bir fotoğrafı tarayıcında LinkedIn, CV, vesikalık oranı veya sosyal medya boyutlarına kırp. Hiçbir şey yüklenmez.",
    crop_btn="Fotoğraf kırp",
    check_h2="Profil fotoğrafın hazır mı?", check_p="Işık, kadraj, ifade ve kıyafetle ilgili sekiz kısa soru; eksikleri düzeltmek için ipuçlarıyla.",
    check_btn="Fotoğrafımı kontrol et",
    tip_h2="Profesyonel fotoğraf ipuçları ve rehberler",
    how_h2="Nasıl çalışır?",
    steps=[("Selfie ekle", "Yüzünün net göründüğü, iyi aydınlatılmış, karşıdan çekilmiş bir fotoğraf kullan. Gündelik bir kare yeterli."),
           ("Arka plan seç", "White, Black, Neutral, Office ve daha fazlası. Ardından “Create Headshot”a dokun."),
           ("Kaydet ve paylaş", "Fotoğraflar'a kaydet ya da hemen paylaş. Her sonuç “Headshot History” bölümünde saklanır.")],
    features_h2="Neler alırsın?",
    features=[("Stüdyo tarzı sonuçlar", "Gündelik bir fotoğraftan temiz ışık, net odak ve iş dünyasına uygun bir görünüm."),
              ("Arka plan stilleri", "Sektörüne uyması için beyaz, siyah, nötr gri, ofis ve daha fazlası."),
              ("İş kıyafeti", "Profesyonel fotoğrafın şık, profesyonel bir görünümle çıkar."),
              ("Geçmiş", "Tüm fotoğrafların arka plan ve tarih bilgisiyle tek bir yerde."),
              ("Kaydet ve paylaş", "Tek dokunuşla Fotoğraflar'a kaydet ya da LinkedIn'e, e-postaya veya bir iş arkadaşına gönder."),
              ("Hesap yok", "Hemen başla, kayıt gerekmez.")],
    shots_h2="Uygulamanın içi",
    shots_alt=["White, Black ve Neutral arka plan stilleriyle Headshot Maker ana ekranı",
               "Sonuç ekranı: nötr arka planlı yeni profesyonel fotoğraf, Save to Photos ve Share düğmeleri",
               "Office, Black, White ve Neutral sonuçlarıyla Headshot History ekranı"],
    faq_h2="Sık sorulan sorular",
    faq=[("Headshot Maker nasıl çalışır?", "Bir selfie ekler, White, Black, Neutral veya Office gibi bir arka plan stili seçer ve “Create Headshot”a dokunursun. Yapay zekâ, kaydedip paylaşabileceğin stüdyo tarzı profesyonel bir fotoğraf oluşturur."),
         ("Nasıl bir fotoğraf yüklemeliyim?", "Karşıdan çekilmiş, ışığı dengeli ve yüzünü hiçbir şeyin kapatmadığı net bir fotoğraf en iyi sonucu verir. Resmî olması gerekmez; bu sayfadaki örnek evde çekilmiş gündelik bir kareden yola çıktı."),
         ("Fotoğrafı LinkedIn'de ve CV'mde kullanabilir miyim?", "Evet, zaten bunun için tasarlandı. Doğru kare veya dikey boyutu almak için bu sitedeki ücretsiz kırpma aracını kullan."),
         ("Hesap açmam gerekiyor mu?", "Hayır. Kayıt olmadan başlayabilirsin."),
         ("Headshot Maker ücretsiz mi?", "Uygulamayı indirmek ücretsiz, uygulama içi satın alma seçenekleri var. Güncel seçenekler için App Store sayfasına bak."),
         ("Android'de var mı?", "Henüz yok. Headshot Maker, iPhone ve iPad için App Store'da. Bu sitedeki kırpma aracı, kontrol listesi ve rehberler her cihazda çalışır.")],
    cta_h2="Profil fotoğrafını bugün yenile",
    cta_p="Tek selfie. Saniyeler içinde profesyonel fotoğraf.",
    footer_app="Uygulama", footer_use="Kullanım alanları", footer_more="Rehberler", footer_legal="Yasal",
    privacy="Gizlilik Politikası", terms="Kullanım Koşulları", copyright="Headshot Maker: AI Photo",
    sticky="Fotoğrafımı oluştur",
    home="Ana sayfa", related="Diğer rehberler", updated="Güncellendi",
    inline_cta="Bu görünümü fotoğraf çekimi olmadan mı istiyorsun? Bir selfie yükle, saniyeler içinde profesyonel fotoğrafını al.",
    back="Ana sayfaya dön",
    example="Headshot Maker ile yapılmış gerçek örnek",
    hub=dict(
        use=("LinkedIn, CV ve İş İçin Profesyonel Profil Fotoğrafı", "Amaca göre profesyonel fotoğraf rehberleri: LinkedIn, CV, kurumsal ekip sayfaları, emlak, sağlık, arkadaşlık profilleri, görüntülü görüşmeler ve fazlası.",
             "Her amaca uygun profesyonel fotoğraf", "LinkedIn'de işe yarayan, CV'de veya ekip sayfasında her zaman doğru olmayabilir. Kullanım alanını seç."),
        bg=("Profil Fotoğrafı Arka Planı: Beyaz, Siyah, Gri mi Ofis mi?", "Profesyonel fotoğrafta hangi arka planı seçmelisin? Beyaz, siyah, nötr gri ve ofis arka planları gerçek örneklerle karşılaştırıldı.",
            "Profesyonel fotoğraf arka planları", "Uygulamadan gerçek örnekler ve her birinin ne zaman kullanılacağı."),
        tip=("Profesyonel Fotoğraf İpuçları: Kıyafet, Işık, Poz ve CV Fotoğrafı", "Pratik rehberler: ne giymeli, yapay zekâ için iyi selfie nasıl çekilir, ışık, yüz ifadesi ve ülkelere göre CV fotoğrafı kuralları.",
             "Profesyonel fotoğraf rehberleri", "Daha iyi bir profesyonel fotoğraf için ihtiyacın olan her şey."),
    ),
    crop=dict(
        title="Ücretsiz Fotoğraf Kırpma: LinkedIn, CV ve Vesikalık Boyutu",
        desc="Fotoğrafını LinkedIn, CV, 35×45 vesikalık oranı veya sosyal medya profilleri için doğru boyuta kırp. Ücretsiz, tarayıcıda çalışır, hiçbir şey yüklenmez.",
        h1="Ücretsiz fotoğraf kırpma aracı",
        intro="Bir fotoğraf seç, formatı belirle, yüzünü kadrajlamak için sürükle ve yakınlaştır, sonra indir. Her şey kendi cihazında olur.",
        pick="Fotoğraf seç", formats="Format", zoom="Yakınlaştır", download="İndir", guide="Gözlerini üst çizgiye yakın, çeneni alt çizginin üstünde tut.",
        empty="Başlamak için bir fotoğraf seç", note="Fotoğrafın cihazından hiç çıkmaz: kırpma işlemi tarayıcında yapılır.",
        presets=[("square", "Kare 1:1 (LinkedIn, çoğu profil)", 1, 1, 800, 800),
                 ("cv", "CV / özgeçmiş 3:4", 3, 4, 900, 1200),
                 ("passport", "Vesikalık oranı 35×45 mm", 35, 45, 827, 1063),
                 ("portrait", "Dikey 4:5 (Instagram)", 4, 5, 1080, 1350),
                 ("wide", "Banner 4:1 (LinkedIn kapak)", 4, 1, 1584, 396)],
        body="""<h2>Profesyonel bir fotoğraf nasıl kırpılır?</h2>
<ul>
<li><b>Baş ve omuzlar:</b> yüzün kadraj yüksekliğinin kabaca yarısını ila üçte ikisini kaplamalı, başının üstünde biraz boşluk kalmalı.</li>
<li><b>Gözler üstten yaklaşık üçte birde:</b> üstteki kılavuz çizgi bu noktayı gösterir. Doğal durur ve dikkati gözlerine çeker.</li>
<li><b>Profiller için ortala:</b> yuvarlak profil fotoğrafları köşeleri keser, bu yüzden kare kırpmalarda yüzünü ortada tut.</li>
<li><b>Fazla kırpma:</b> başının üstünü veya çeneni kesmek çoğu platformda kazara olmuş gibi görünür.</li>
</ul>
<h2>Formatlar hakkında</h2>
<p>Kare format LinkedIn ve genellikle daire olarak gösterilen çoğu profil fotoğrafı için uygundur. 3:4 dikey, CV ve özgeçmiş fotoğrafları için yaygın bir orandır. 35×45 mm vesikalık kırpma birçok ülkede kullanılan oranla aynıdır; ancak resmî pasaport ve kimlik fotoğraflarının katı kuralları vardır (düz arka plan, nötr ifade, düzenleme yok), bu yüzden mutlaka ilgili kurumun şartlarını kontrol et. Yapay zekâ ile üretilmiş bir fotoğraf resmî belgeler için uygun değildir.</p>""",
        faq=[("Fotoğrafım bir yere yükleniyor mu?", "Hayır. Kırpma aracı tarayıcının canvas özelliğini kullanır; fotoğraf cihazında kalır ve hiçbir sunucuya gönderilmez."),
             ("LinkedIn profil fotoğrafı boyutu ne olmalı?", "LinkedIn daire olarak gösterilen kare bir görsel kullanır. En az 400×400 piksellik kare bir kırpma iyi sonuç verir; bu araç 800×800 olarak dışa aktarır."),
             ("Yapay zekâ ile yapılmış fotoğrafı pasaportta kullanabilir miyim?", "Hayır. Pasaport ve kimlik fotoğrafları resmî kurallara uyan, düzenlenmemiş ve yeni çekilmiş fotoğraflar olmalıdır. Yapay zekâ fotoğraflarını profiller, CV'ler ve web siteleri için kullan.")],
    ),
    check=dict(
        title="Profil Fotoğrafı Kontrol Listesi: Fotoğrafın Profesyonel mi?",
        desc="Fotoğrafının ışığı, kadrajı, arka planı, ifadesi ve kıyafetiyle ilgili 8 kısa soruyu yanıtla. Bir puan ve fotoğrafını iyileştirecek net ipuçları al.",
        h1="Profil fotoğrafın hazır mı? 8 maddelik kontrol listesi",
        intro="Şu anki profil fotoğrafına bak ve dürüstçe yanıtla. Bir puan ve en büyük farkı yaratacak düzeltmeleri alacaksın.",
        btn="Puanımı göster", result="Fotoğraf puanın", yes="Evet", no="Hayır",
        levels=[(8, "Kullanıma hazır", "Fotoğrafın tüm maddeleri karşılıyor. Güncel tut: görünümün değiştiğinde yenile."),
                (6, "Az kaldı", "Birkaç düzeltme fotoğrafını çok daha profesyonel gösterecek."),
                (0, "Yeni bir fotoğraf zamanı", "Birkaç temel eksik var. Yeni bir fotoğraf daha güçlü bir ilk izlenim bırakır.")],
        qs=[("light", "Yüzün sert gölgeler veya karanlık bir taraf olmadan eşit şekilde aydınlanmış mı?", "Yüzünü bir pencereye veya yumuşak bir ışık kaynağına dön; tavan ışığından ve doğrudan güneşten kaçın."),
            ("sharp", "Fotoğraf net mi, odak gözlerinde mi?", "Lensi temizle, gözlerine odaklanmak için dokun ve telefonu sabit tut."),
            ("frame", "Yüzünün kadrajın büyük kısmını kapladığı bir baş-omuz çekimi mi?", "Baş ve omuzları içerecek şekilde kırp; ücretsiz kırpma aracını kullan."),
            ("eyes", "Kameraya bakıyor musun?", "Ekrana değil, lense bak."),
            ("smile", "Samimi ve rahat görünüyor musun?", "Hafif, doğal bir gülümseme çoğu alanda işe yarar. Çekimden önce omuzlarını gevşet ve nefesini ver."),
            ("bg", "Arka plan düz veya hafif bulanık mı, dağınıklık yok mu?", "Düz bir duvar kullan ya da yapay zekânın arka planı beyaz, gri, siyah veya ofisle değiştirmesine izin ver."),
            ("outfit", "Alanında önemli bir toplantıya gider gibi mi giyinmişsin?", "Düz renkler; kalabalık desen veya logo olmasın."),
            ("recent", "Fotoğraf son iki yıl içinde mi çekildi ve bugünkü haline benziyor mu?", "İnsanlar seninle tanıştıklarında seni tanıyabilmeli.")],
        body="""<h2>Neden bu sekiz madde?</h2>
<p>İşe alımcılar, müşteriler ve iş arkadaşları hızlı karar verir. Kameraya rahat bir ifadeyle baktığın, net ve iyi aydınlatılmış bir fotoğraf özgüvenli ve güvenilir görünür. Dağınıklık, gölgeler ve eski fotoğraflar dikkati senden uzaklaştırır.</p>
<h2>En hızlı düzeltmeler</h2>
<ol class="checks">
<li><b>Işık:</b> gündüz yüzünü bir pencereye dönerek dur.</li>
<li><b>Kadraj:</b> kamera göz hizasında, baş ve omuzlar kadrajda.</li>
<li><b>Arka plan:</b> düz bir duvar ya da temiz bir stüdyo arka planıyla değiştir.</li>
<li><b>İfade:</b> seri çekim yap ve gözlerinin de gülümsediği kareyi seç.</li>
</ol>""",
        faq=[("Bir fotoğrafı profesyonel gösteren nedir?", "Eşit ışık, gözlerde net odak, baş-omuz kadrajı, temiz bir arka plan, göz teması ve uygun kıyafet."),
             ("Profil fotoğrafımı ne sıklıkla yenilemeliyim?", "Görünümün belirgin şekilde değiştiğinde ya da kabaca iki üç yılda bir."),
             ("Yanıtlarım kaydediliyor mu?", "Hayır. Kontrol listesi tarayıcında çalışır; hiçbir şey saklanmaz veya gönderilmez.")],
    ),
    disclaimer="İpuçları genel bilgi niteliğindedir. Resmî fotoğrafların (pasaport, kimlik, vize, biyometrik vesikalık) şartlarını yetkili kurumlar belirler; yapay zekâ ile üretilmiş görseller bunlar için kabul edilmez.",
    not_found=("Sayfa bulunamadı", "Bu sayfa mevcut değil. Profesyonel fotoğraf rehberlerine veya ücretsiz kırpma aracına göz at."),
)
