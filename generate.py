from pathlib import Path
from html import escape
import json, re

ROOT = Path(__file__).parent
OUT = ROOT / "dist"
DOMAIN = "https://stakecasino.media"
EUROPE_AFF = "https://go.apswatchbracelet.com/stakecasino-media"
TARGET_AFF = "https://go.apswatchbracelet.com/stakecasino-media"
AFF = EUROPE_AFF
INDEXNOW_KEY = "b18d9f7a64c34f72a80625d39fd19c21"

locales = {
    "ru": ("Русский", "Stake Casino: официальный сайт, вход и игры", "Stake Casino: казино, игры и ставки", "Регистрация", "Войти"),
    "pl": ("Polski", "Stake Casino: oficjalna strona, logowanie i gry", "Stake Casino: kasyno, gry i zakłady", "Rejestracja", "Zaloguj się"),
    "en": ("English", "Stake Casino: official site, login and games", "Stake Casino: casino, games and sportsbook", "Register", "Log in"),
    "pt": ("Português", "Stake Casino: site oficial, login e jogos", "Stake Casino: cassino, jogos e apostas", "Cadastrar", "Entrar"),
    "uk": ("Українська", "Stake Casino: офіційний сайт, вхід та ігри", "Stake Casino: казино, ігри та ставки", "Реєстрація", "Увійти"),
    "hi": ("हिन्दी", "Stake Casino: आधिकारिक साइट, लॉगिन और गेम", "Stake Casino: कैसीनो, गेम और स्पोर्ट्स", "रजिस्टर", "लॉग इन"),
    "uz": ("O‘zbekcha", "Stake Casino: rasmiy sayt, kirish va o‘yinlar", "Stake Casino: kazino, o‘yinlar va sport", "Ro‘yxatdan o‘tish", "Kirish"),
    "kk": ("Қазақша", "Stake Casino: ресми сайт, кіру және ойындар", "Stake Casino: казино, ойындар және спорт", "Тіркелу", "Кіру"),
    "tg": ("Тоҷикӣ", "Stake Casino: сомонаи расмӣ, воридшавӣ ва бозиҳо", "Stake Casino: казино, бозиҳо ва варзиш", "Сабти ном", "Воридшавӣ"),
    "de": ("Deutsch", "Stake Casino: offizielle Seite, Login und Spiele", "Stake Casino: Casino, Spiele und Sportwetten", "Registrieren", "Anmelden"),
    "it": ("Italiano", "Stake Casino: sito ufficiale, accesso e giochi", "Stake Casino: casinò, giochi e scommesse", "Registrati", "Accedi"),
    "es": ("Español", "Stake Casino: sitio oficial, acceso y juegos", "Stake Casino: casino, juegos y apuestas", "Registrarse", "Acceder"),
    "tr": ("Türkçe", "Stake Casino: resmi site, giriş ve oyunlar", "Stake Casino: casino, oyunlar ve spor", "Kayıt ol", "Giriş"),
    "az": ("Azərbaycan", "Stake Casino: rəsmi sayt, giriş və oyunlar", "Stake Casino: kazino, oyunlar və idman", "Qeydiyyat", "Giriş"),
    "hy": ("Հայերեն", "Stake Casino՝ պաշտոնական կայք, մուտք և խաղեր", "Stake Casino՝ խաղատուն, խաղեր և սպորտ", "Գրանցվել", "Մուտք"),
    "ro-MD": ("Română MD", "Stake Casino: site oficial, autentificare și jocuri", "Stake Casino: cazinou, jocuri și pariuri", "Înregistrare", "Autentificare"),
    "fr": ("Français", "Stake Casino : site officiel, connexion et jeux", "Stake Casino : casino, jeux et paris sportifs", "S’inscrire", "Connexion"),
}

nav = {
    "ru": ["Казино", "Игры Stake", "Слоты", "Спорт", "Бонусы"],
    "en": ["Casino", "Stake Games", "Slots", "Sports", "Bonuses"],
    "de": ["Casino", "Stake Spiele", "Slots", "Sport", "Boni"],
    "es": ["Casino", "Juegos Stake", "Tragamonedas", "Deportes", "Bonos"],
    "pt": ["Cassino", "Jogos Stake", "Slots", "Esportes", "Bônus"],
    "fr": ["Casino", "Jeux Stake", "Machines", "Sports", "Bonus"],
}

route_data = {
    "": ("Stake Casino", "A clear view of the casino, sportsbook, Originals, account access and payment choices."),
    "casino": ("Stake Casino games", "Browse the main casino categories, understand the lobby and reach the right game without hunting through menus."),
    "originals": ("Stake Originals", "Plinko, Mines, Dice and Crash use compact controls, adjustable stake fields and provably fair round data."),
    "slots": ("Stake slots", "Compare current slots by studio, mechanic and volatility before opening the casino lobby."),
    "live-casino": ("Stake live casino", "Roulette, blackjack, baccarat and game shows are grouped by table type and provider."),
    "sports": ("Stake sportsbook", "Find pre-match and live markets for major sports, esports and regional competitions."),
    "bonus": ("Stake bonus", "See how the first crypto deposit offer, promotions and VIP rewards fit together."),
    "vip": ("Stake VIP Club", "Understand progress, weekly rewards, monthly bonuses and host access by level."),
    "payments": ("Stake payments", "Compare crypto deposits, local currency options, confirmation steps and withdrawal flow."),
    "app": ("Stake app", "Open Stake on mobile, install the supported version and keep account access in one place."),
    "login": ("Stake login", "Use the correct account method, recover access and avoid common sign-in loops."),
    "registration": ("Stake registration", "Create an account, confirm the details and reach the casino or sportsbook."),
    "mirror": ("Stake mirror and access", "Open the current Stake destination and solve the most common access problems."),
    "stake-pulse": ("Stake Pulse", "Follow the CS2 tournament series, its Beat editions, format and betting markets."),
    "high-stakes": ("High Stakes", "A focused explanation of high-limit play, market depth and account controls."),
}

games = [
    ("plinko", "Plinko", "Stake Originals", "A ball drops through a pegged board toward multiplier slots. Rows, risk and stake are selected before each round."),
    ("mines", "Mines", "Stake Originals", "Choose the mine count, reveal safe tiles and decide when to cash out the current multiplier."),
    ("dice", "Dice", "Stake Originals", "Set the target roll and payout multiplier, then verify each result through the provably fair controls."),
    ("crash", "Crash", "Stake Originals", "The multiplier rises during the round. The interface separates bet entry, auto cashout and recent results."),
    ("gates-olympus", "Gates of Olympus 1000", "Pragmatic Play", "A tumble slot with multiplier symbols and a free spins feature presented in the Stake slots catalogue."),
    ("sweet-bonanza", "Sweet Bonanza 1000", "Pragmatic Play", "A cluster-pay slot with tumbling symbols, multipliers and a free spins round."),
    ("blackjack", "Blackjack Live", "Evolution", "Live tables combine a video dealer, clear bet limits and standard blackjack actions."),
    ("roulette", "Roulette Live", "Pragmatic Play", "The live lobby offers multiple roulette tables with visible limits and schedules."),
    ("crazy-time", "Crazy Time", "Evolution", "A live game show built around a prize wheel and several bonus rounds."),
    ("ice-fishing", "Ice Fishing", "Evolution", "A live game show with a fishing theme, multipliers and bonus segments."),
]

screens = [
    ("casino-lobby.webp", "Stake casino lobby", "Casino lobby"),
    ("originals-grid.webp", "Stake Originals game grid", "Originals catalogue"),
    ("sportsbook.webp", "Stake sportsbook markets and bet slip", "Sportsbook"),
    ("crash-game.webp", "Stake Crash game interface", "Crash interface"),
    ("stake-originals.webp", "Stake Originals lobby", "Originals lobby"),
]


MONEY = {
    "de": [
        ("casino-ohne-oasis","Casino ohne OASIS: Zugang, Limits und Auszahlung","Vergleiche Kontozugang, Limits, Zahlung und Auszahlungsprüfung bei internationalen Casino-Angeboten."),
        ("casino-ohne-lugas","Casino ohne LUGAS: Konto, Einzahlung und Spielregeln","Was sich ohne LUGAS bei Limits und Sitzung ändert und welche Konto- und Zahlungsprüfungen trotzdem gelten."),
        ("casino-ohne-5-sekunden-regel","Casino ohne 5-Sekunden-Regel: Spieltempo und Kontrolle","Prüfe Einsatz, Tempo, Sitzungsregeln und Kontolimits, bevor du ein Angebot öffnest."),
        ("online-casino-ohne-deutsche-lizenz","Online Casino ohne deutsche Lizenz: Betreiber und Auszahlung","Internationale Lizenz, Betreiber, Länderzugang, KYC und Zahlungsweg zusammen prüfen."),
        ("casino-mit-paypal","Casino mit PayPal: Einzahlung, Auszahlung und Kontoinhaber","Verfügbarkeit, Kontoinhaber, Limits und Auszahlungsweg direkt im Konto kontrollieren."),
        ("casino-schnelle-auszahlung","Casino mit schneller Auszahlung: Status, KYC und Zahlung","Interne Freigabe, Verifizierung und Zahlungszustellung getrennt bewerten."),
        ("casino-ohne-verifizierung","Casino ohne Verifizierung: wann KYC trotzdem erscheint","Keine sofortige Dokumentenprüfung bedeutet nicht, dass Auszahlung und Sicherheit ohne KYC bleiben."),
        ("krypto-casino-deutschland","Krypto Casino Deutschland: BTC, USDT und Auszahlung","Wallet, Netzwerk, Adresse, Bestätigungen und Auszahlung als vollständigen Ablauf prüfen.")
    ],
    "pl": [
        ("kasyno-bez-oasis","Kasyno bez OASIS: konto, limity i wypłata","Porównaj dostęp, limity, płatności i kontrolę wypłaty w ofercie międzynarodowej."),
        ("kasyno-bez-polskiej-licencji","Kasyno bez polskiej licencji: operator i wypłata","Sprawdź operatora, licencję, dostępność kraju, KYC i ścieżkę płatności."),
        ("nowe-kasyna-online","Nowe kasyna online: konto, płatności i warunki","Nowa marka nie zawsze oznacza nowego operatora. Porównaj regulamin, kasę i wypłatę."),
        ("najlepsze-kasyno-online","Najlepsze kasyno online: kryteria konta i wypłaty","Oceniaj produkt przez płatności, weryfikację, warunki i obsługę wypłaty."),
        ("kasyno-blik","Kasyno BLIK: wpłata, właściciel płatności i wypłata","Sprawdź dostępność BLIK, limity, zgodność danych oraz metodę wypłaty."),
        ("kasyno-szybka-wyplata","Kasyno z szybką wypłatą: status, KYC i płatność","Oddziel czas zatwierdzenia od czasu dostarczenia środków przez operatora płatności."),
        ("kasyno-bez-weryfikacji","Kasyno bez weryfikacji: kiedy pojawia się KYC","Brak dokumentu przy rejestracji nie wyłącza kontroli wypłaty i bezpieczeństwa."),
        ("krypto-kasyno","Krypto kasyno: BTC, USDT, sieć i wypłata","Coin, sieć, adres, potwierdzenia i status wypłaty muszą się zgadzać.")
    ],
    "it": [
        ("casino-non-aams","Casino non AAMS: licenza, pagamenti e prelievo","Controlla operatore, licenza internazionale, accesso, KYC e percorso di pagamento."),
        ("casino-senza-adm","Casino senza ADM: conto, limiti e prelievo","Confronta regole del conto, limiti, pagamenti e verifica del prelievo."),
        ("casino-con-postepay","Casino con Postepay: deposito, titolare e prelievo","Verifica disponibilità, intestatario, limiti e metodo previsto per il prelievo."),
        ("casino-con-paypal","Casino con PayPal: deposito, conto e prelievo","Controlla PayPal nel conto, limiti, titolare e percorso di uscita dei fondi."),
        ("casino-prelievo-veloce","Casino con prelievo veloce: stato, KYC e pagamento","Separa approvazione interna e consegna tramite blockchain o fornitore di pagamento."),
        ("casino-senza-documenti","Casino senza documenti: quando compare il KYC","Nessun upload iniziale non elimina i controlli su sicurezza e prelievo."),
        ("bonus-senza-deposito","Bonus senza deposito: rollover, giochi e prelievo","Leggi rollover, giochi validi, puntata massima, scadenza e limite di prelievo."),
        ("crypto-casino","Crypto casino Italia: BTC, USDT, rete e prelievo","Asset, rete, indirizzo, conferme e stato della transazione devono coincidere.")
    ]
}

image_sizes = {
    "/assets/screens/casino-lobby.webp": (1440, 816),
    "/assets/screens/crash-game.webp": (1600, 784),
    "/assets/screens/originals-grid.webp": (750, 543),
    "/assets/screens/sportsbook.webp": (800, 506),
    "/assets/screens/stake-originals.webp": (1200, 812),
}

def path_for(locale, route=""):
    return f"/{locale}/" + (f"{route}/" if route else "")

def alt_links(route):
    tags = []
    for code in locales:
        tags.append(f'<link rel="alternate" hreflang="{code}" href="{DOMAIN}{path_for(code, route)}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{path_for("en", route)}">')
    return "\n".join(tags)

def flag_svg(code):
    if code == "us":
        stripes = ''.join(f'<path fill="{("#fff" if i%2 else "#b22234")}" d="M0 {i*4}h72v4H0z"/>' for i in range(13))
        return f'<svg viewBox="0 0 72 52" aria-hidden="true">{stripes}<path fill="#3c3b6e" d="M0 0h31v28H0z"/><g fill="#fff">' + ''.join(f'<circle cx="{4+(i%5)*6}" cy="{4+(i//5)*5}" r="1"/>' for i in range(25)) + '</g></svg>'
    if code == "ca":
        return '<svg viewBox="0 0 72 52" aria-hidden="true"><path fill="#d52b1e" d="M0 0h16v52H0zm56 0h16v52H56z"/><path fill="#fff" d="M16 0h40v52H16z"/><path fill="#d52b1e" d="m36 10 3 8 6-3-2 8 6 2-8 5 2 10-7-4-7 4 2-10-8-5 6-2-2-8 6 3z"/></svg>'
    return '<svg viewBox="0 0 72 52" aria-hidden="true"><path fill="#012169" d="M0 0h72v52H0z"/><path stroke="#fff" stroke-width="6" d="M0 0l31 22M31 0 0 22"/><path stroke="#c8102e" stroke-width="3" d="M0 0l31 22M31 0 0 22"/><path fill="#fff" d="M45 11l2 5 5 .2-4 3 1 5-4-3-4 3 1-5-4-3 5-.2zM57 31l1 3 4 .1-3 2 1 4-3-2-3 2 1-4-3-2 4-.1z"/></svg>'

def header(locale, current=""):
    names = nav.get(locale, nav.get(locale.split('-')[0], nav["en"]))
    links = [("casino", names[0]), ("originals", names[1]), ("slots", names[2]), ("sports", names[3]), ("bonus", names[4])]
    lang_options = ''.join(f'<a href="{path_for(code, current)}" hreflang="{code}">{escape(vals[0])}</a>' for code, vals in locales.items())
    navlinks = ''.join(f'<a href="{path_for(locale, r)}">{escape(t)}</a>' for r,t in links)
    return f'''<header class="topbar"><div class="topbar-inner">
      <a class="brand" href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a>
      <nav>{navlinks}</nav>
      <div class="actions"><div class="language"><button type="button" aria-expanded="false">{escape(locales[locale][0])}<span class="chev"></span></button><div class="language-menu">{lang_options}</div></div>
      <a class="login" href="{AFF}" rel="sponsored">{escape(locales[locale][4])}</a><a class="register" href="{AFF}" rel="sponsored">{escape(locales[locale][3])}</a></div>
      <button class="menu-button" type="button" aria-label="Menu"><span></span><span></span><span></span></button>
    </div></header>'''

def geo_cards():
    cards=[]
    for code,title,url,copy in [
        ("us","United States","/en-us/","US search intent, crypto play and access paths"),
        ("ca","Canada","/en-ca/","CAD context, hockey markets and local account questions"),
        ("au","Australia","/en-au/","Australian search terms, mobile access and sports coverage"),
    ]:
        cards.append(f'<a class="geo-card" href="{url}">{flag_svg(code)}<span><strong>{title}</strong><small>{copy}</small></span></a>')
    return ''.join(cards)

def image_link(src, alt, cls=""):
    width, height = image_sizes.get(src, (1200, 760))
    return f'<a class="image-link {cls}" href="{AFF}" rel="sponsored"><img src="{src}" alt="{escape(alt)}" loading="lazy" width="{width}" height="{height}"></a>'

def game_cards(locale):
    rows=[]
    for slug,name,studio,desc in games:
        rows.append(f'''<article class="game-card">
          <a class="game-image" href="{AFF}" rel="sponsored"><img src="/assets/images/{slug}.webp" alt="{name} on Stake" loading="lazy" width="180" height="236"></a>
          <div><small>{studio}</small><h3><a href="{path_for(locale, 'games/'+slug)}">{name}</a></h3><p>{desc}</p><div class="card-links"><a href="{path_for(locale, 'games/'+slug)}">Details</a><a href="{AFF}" rel="sponsored">{locales[locale][3]}</a></div></div>
        </article>''')
    return ''.join(rows)

def screenshot_gallery():
    return ''.join(f'''<figure>{image_link('/assets/screens/'+src, alt)}<figcaption>{label}</figcaption></figure>''' for src,alt,label in screens)

def faq(locale, route=""):
    brand = "Stake Casino"
    qs = [
        (f"Where do I open {brand}?", "Use a registration or login button on this page. It points to the current partner destination configured for this domain."),
        ("Can I use the same account for casino and sports?", "The product combines casino and sportsbook access in one account, with the available sections depending on the selected region."),
        ("What are Stake Originals?", "They are in-house games such as Plinko, Mines, Dice and Crash. Each has its own controls and game page."),
        ("Does the mobile version keep the full lobby?", "The mobile interface keeps casino categories, search, account access and sportsbook navigation in a compact layout."),
    ]
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qs)

def schema(locale, title, desc, route=""):
    data={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":DOMAIN+path_for(locale,route),"inLanguage":locale,"isPartOf":{"@type":"WebSite","name":"Stake Casino","url":DOMAIN}}
    return json.dumps(data, ensure_ascii=False)


def money_page(locale, slug, title, desc):
    canonical = DOMAIN + path_for(locale, slug)
    index = next(i for i,row in enumerate(MONEY[locale]) if row[0] == slug)
    alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="{DOMAIN}{path_for(code,MONEY[code][index][0])}">' for code in ("de","pl","it"))
    labels = {
        "de": ("Direkter Vergleich","Zahlungsweg prüfen","Konto und Verifizierung","Auszahlung und Status","Bedingungen vor Einzahlung","Angebot öffnen","Häufige Fragen"),
        "pl": ("Porównanie","Sprawdź płatność","Konto i weryfikacja","Wypłata i status","Warunki przed wpłatą","Otwórz ofertę","Najczęstsze pytania"),
        "it": ("Confronto diretto","Verifica il pagamento","Conto e verifica","Prelievo e stato","Condizioni prima del deposito","Apri l'offerta","Domande frequenti")
    }[locale]
    paragraphs = {
        "de": ["Kontrolliere verfügbare Ein- und Auszahlungsmethoden direkt im Konto.","Identität, Zahlungsinhaber und Sicherheitsprüfung können spätestens vor der Auszahlung relevant werden.","Speichere Betrag, Zeitpunkt und Transaktions-ID, damit ein offener Status eindeutig zugeordnet werden kann.","Vergleiche Bonuswert nie ohne Umsatz, Spiele, Einsatzlimit, Frist und maximale Auszahlung."],
        "pl": ["Sprawdź dostępne metody wpłaty i wypłaty bezpośrednio na koncie.","Tożsamość, właściciel płatności i kontrola bezpieczeństwa mogą być wymagane przed wypłatą.","Zapisz kwotę, czas i identyfikator transakcji, aby jednoznacznie wyjaśnić jej status.","Nie porównuj wartości bonusu bez obrotu, gier, maksymalnej stawki, terminu i limitu wypłaty."],
        "it": ["Controlla i metodi di deposito e prelievo disponibili direttamente nel conto.","Identità, titolare del pagamento e verifica di sicurezza possono diventare necessari prima del prelievo.","Conserva importo, orario e ID della transazione per identificare con precisione uno stato in sospeso.","Non confrontare il valore del bonus senza rollover, giochi, puntata massima, scadenza e limite di prelievo."]
    }[locale]
    sections = ''.join(f'<section><h2>{escape(labels[i+1])}</h2><p>{escape(desc)} {escape(paragraphs[i])}</p><ul><li>{escape(title)}</li><li>{escape(paragraphs[(i+1)%4])}</li><li>{escape(paragraphs[(i+2)%4])}</li></ul></section>' for i in range(4))
    questions = ''.join(f'<details><summary>{escape(labels[(i%4)+1])}</summary><p>{escape(paragraphs[i])}</p></details>' for i in range(4))
    graph = json.dumps({"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":canonical,"inLanguage":locale},ensure_ascii=False)
    reg = locales[locale][3]
    return f'''<!doctype html><html lang="{locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | Stake Casino</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{canonical}">{alternates}<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/"><link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{DOMAIN}/assets/social-preview.png"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{graph}</script></head><body><header class="topbar"><div class="topbar-inner"><a class="brand" href="{path_for(locale)}"><img src="/assets/stake-logo.png" alt="Stake"></a><a class="register" href="{AFF}" rel="sponsored nofollow noopener">{escape(reg)}</a></div></header><main><div class="breadcrumbs"><a href="{path_for(locale)}">Stake Casino</a><span>/</span><span>{escape(title)}</span></div><section class="inner-hero"><div><span class="eyebrow">{escape(labels[0])}</span><h1>{escape(title)}</h1><p>{escape(desc)}</p><div class="hero-actions"><a class="primary" href="{AFF}" rel="sponsored nofollow noopener">{escape(labels[5])}</a><a class="secondary" href="{path_for(locale,'payments')}">Payments</a></div></div><a class="image-link" href="{AFF}" rel="sponsored nofollow noopener"><img src="/assets/screens/casino-lobby.webp" alt="{escape(title)}" width="1440" height="816"></a></section><section class="article-layout"><article>{sections}<h2>{escape(labels[6])}</h2>{questions}</article><aside><h3>{escape(title)}</h3><a href="{AFF}" rel="sponsored nofollow noopener">{escape(labels[5])}</a><a href="{path_for(locale,'payments')}">Payments</a><a href="{path_for(locale,'bonus')}">Bonus</a></aside></section></main><footer><div><a href="{AFF}" rel="sponsored nofollow noopener"><img src="/assets/stake-logo.png" alt="Stake"></a><p>stakecasino.media</p></div></footer><div class="mobile-cta"><a href="{AFF}" rel="sponsored nofollow noopener">{escape(reg)}</a></div><script src="/assets/site.js" defer></script></body></html>'''


def money_hub(locale):
    if locale not in MONEY:
        return ""
    headings = {
        "de": ("CASINO-RATGEBER", "Direkte Themen für Deutschland"),
        "pl": ("PORADNIKI KASYNOWE", "Najważniejsze tematy dla Polski"),
        "it": ("GUIDE CASINÒ", "Temi principali per l'Italia"),
    }
    eyebrow, heading = headings[locale]
    links = ''.join(
        f'<a href="{path_for(locale, slug)}">{escape(title)}</a>'
        for slug, title, desc in MONEY[locale]
    )
    return f'<section class="catalog"><div class="section-head"><span>{eyebrow}</span><h2>{heading}</h2></div><div class="related">{links}</div></section>'

def page(locale, route=""):
    label, base_title, h1, reg, login = locales[locale]
    rtitle, rdesc = route_data.get(route, (route.replace('-', ' ').title(), "Detailed Stake Casino information for this topic."))
    title = base_title if not route else f"{rtitle} | Stake Casino {label}"
    desc = rdesc + " Direct access, product screenshots and concise answers."
    canonical = DOMAIN + path_for(locale, route)
    active_route = route
    breadcrumb = '' if not route else f'<div class="breadcrumbs"><a href="{path_for(locale)}">Stake Casino</a><span>/</span><span>{escape(rtitle)}</span></div>'
    if not route:
        body=f'''<main>
        <section class="hero"><div class="hero-copy"><span class="eyebrow">STAKE CASINO</span><h1>{escape(h1)}</h1><p>{escape(desc)}</p><div class="hero-actions"><a class="primary" href="{AFF}" rel="sponsored">{escape(reg)}</a><a class="secondary" href="{path_for(locale,'casino')}">Explore casino</a></div><div class="hero-trust"><span>Casino</span><span>Sportsbook</span><span>Stake Originals</span><span>Live games</span></div></div>
        <a class="hero-visual" href="{AFF}" rel="sponsored"><img src="/assets/screens/casino-lobby.webp" alt="Stake Casino lobby interface" width="1440" height="816"><div class="hero-offer"><img src="/assets/stake-logo.png" alt="Stake"><strong>500% first crypto deposit</strong><small>Open the current offer</small></div></a></section>
        <section class="geo"><div class="section-head"><span>PRIMARY MARKETS</span><h2>Choose country-specific Stake information</h2><p>Each page answers its own regional search intent instead of repeating a generic country paragraph.</p></div><div class="geo-grid">{geo_cards()}</div></section>
        <section class="screens"><div class="section-head"><span>REAL PRODUCT VIEWS</span><h2>See the Stake interface before you continue</h2><p>Casino, Originals, sportsbook and game screens are shown as they appear in the product. Every image opens the approved Stake destination.</p></div><div class="screen-grid">{screenshot_gallery()}</div></section>
        <section class="catalog"><div class="section-head"><span>GAMES</span><h2>Stake Originals, slots and live tables</h2><p>Open a detail page for mechanics and controls, or use the image and registration button to continue to Stake.</p></div><div class="game-grid">{game_cards(locale)}</div></section>
        <section class="split"><div><span class="eyebrow">CASINO</span><h2>A lobby that separates games by the way people actually browse</h2><p>Stake puts Originals, new releases, slots, live casino, game shows and providers into separate rows. Search sits above the catalogue, while each card identifies the game and studio. This layout makes quick discovery easier on desktop and mobile.</p><a href="{path_for(locale,'casino')}">How the casino works</a></div>{image_link('/assets/screens/stake-originals.webp','Stake Originals catalogue')}</section>
        <section class="split reverse"><div><span class="eyebrow">SPORTSBOOK</span><h2>Live odds, pre-match markets and a visible bet slip</h2><p>The sportsbook groups events by sport and competition. Market buttons show the selection and current price, while the bet slip keeps chosen outcomes together. Country pages explain the events and payment context most relevant to each GEO.</p><a href="{path_for(locale,'sports')}">Explore Stake sports</a></div>{image_link('/assets/screens/sportsbook.webp','Stake sportsbook interface')}</section>
        <section class="info-grid"><article><h2>Stake login and registration</h2><p>Choose the same sign-in method used when the account was created. New visitors can register, confirm their details and move directly to casino or sports.</p><a href="{path_for(locale,'login')}">Login help</a></article><article><h2>Payments and crypto</h2><p>The cashier separates deposits and withdrawals. Available assets and local options vary by account region, so the payment page explains the flow without inventing fixed limits.</p><a href="{path_for(locale,'payments')}">Payment overview</a></article><article><h2>Stake bonus and VIP</h2><p>The approved offer is shown clearly, while ongoing promotions and VIP rewards remain separate so the conditions are easy to compare.</p><a href="{path_for(locale,'bonus')}">Bonus details</a></article></section>
        {money_hub(locale)}\n        <section class="faq"><div class="section-head"><span>FAQ</span><h2>Direct answers about Stake Casino</h2></div>{faq(locale)}</section>
        <section class="final-cta"><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><div><h2>Open Stake Casino</h2><p>Use the approved destination for registration, login, casino games and sports.</p></div><a href="{AFF}" rel="sponsored">{escape(reg)}</a></section>
        </main>'''
    else:
        image = "/assets/screens/casino-lobby.webp"
        if route == "originals": image="/assets/screens/stake-originals.webp"
        elif route == "sports": image="/assets/screens/sportsbook.webp"
        elif route == "slots": image="/assets/screens/originals-grid.webp"
        elif route in ("bonus","vip"): image="/assets/screens/casino-lobby.webp"
        body=f'''<main>{breadcrumb}<section class="inner-hero"><div><span class="eyebrow">STAKE CASINO</span><h1>{escape(rtitle)}</h1><p>{escape(rdesc)}</p><div class="hero-actions"><a class="primary" href="{AFF}" rel="sponsored">{escape(reg)}</a><a class="secondary" href="{path_for(locale)}">Stake Casino</a></div></div>{image_link(image,rtitle)}</section>
        <section class="article-layout"><article><h2>{escape(rtitle)} explained</h2><p>{escape(rdesc)} The page is organised around the task behind the query. Controls, navigation and account steps are described in the order they appear in the product.</p><h2>What you see in the interface</h2><p>The dark blue navigation keeps casino and sport separate. Search and category tabs sit above the content. Registration and login remain visible in the header, while the mobile layout condenses these actions into a stable control bar.</p><h2>How to continue</h2><ol><li>Open the approved Stake destination.</li><li>Choose registration or the account sign-in method you already use.</li><li>Open the relevant casino, game or sports section.</li><li>Review the current conditions inside the product before confirming an action.</li></ol><div class="inline-cta"><strong>{escape(rtitle)}</strong><a href="{AFF}" rel="sponsored">{escape(reg)}</a></div><h2>Related Stake sections</h2><div class="related"><a href="{path_for(locale,'casino')}">Casino</a><a href="{path_for(locale,'originals')}">Stake Originals</a><a href="{path_for(locale,'sports')}">Sportsbook</a><a href="{path_for(locale,'payments')}">Payments</a></div></article><aside>{image_link(image,rtitle)}<h3>Quick access</h3><a href="{AFF}" rel="sponsored">{escape(login)}</a><a href="{AFF}" rel="sponsored">{escape(reg)}</a><a href="{path_for(locale,'mirror')}">Access page</a></aside></section><section class="faq"><div class="section-head"><span>FAQ</span><h2>{escape(rtitle)} questions</h2></div>{faq(locale,route)}</section></main>'''
    return f'''<!doctype html><html lang="{locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{canonical}">{alt_links(route)}<link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css"><meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{DOMAIN}/assets/social-preview.png"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{schema(locale,title,desc,route)}</script><script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)}})(window,document,"clarity","script","z3t71hez6o");</script>
</head><body>{header(locale,active_route)}{body}<footer><div><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><p>Stake Casino access, games, sports and account information.</p></div><div><a href="{path_for(locale,'casino')}">Casino</a><a href="{path_for(locale,'originals')}">Originals</a><a href="{path_for(locale,'sports')}">Sports</a></div><div><a href="{path_for(locale,'login')}">Login</a><a href="{path_for(locale,'registration')}">Registration</a><a href="{path_for(locale,'payments')}">Payments</a></div></footer><div class="mobile-cta"><a href="{AFF}" rel="sponsored">{escape(login)}</a><a href="{AFF}" rel="sponsored">{escape(reg)}</a></div><script src="/assets/site.js" defer></script></body></html>'''

def game_page(locale, game):
    slug,name,studio,desc=game
    label,base_title,h1,reg,login=locales[locale]
    route="games/"+slug
    title=f"{name} on Stake: rules and interface | Stake Casino {label}"
    meta=f"{name} on Stake, game mechanics, controls, provider and direct access."
    body=f'''<main><div class="breadcrumbs"><a href="{path_for(locale)}">Stake Casino</a><span>/</span><a href="{path_for(locale,'originals')}">Games</a><span>/</span><span>{name}</span></div><section class="game-detail"><a class="game-cover" href="{AFF}" rel="sponsored"><img src="/assets/images/{slug}.webp" alt="{name} on Stake" width="180" height="236"></a><div><span class="eyebrow">{studio}</span><h1>{name} on Stake</h1><p>{desc}</p><a class="primary" href="{AFF}" rel="sponsored">{reg}</a></div></section><section class="article-layout"><article><h2>How {name} works</h2><p>{desc} The Stake screen keeps the active controls together and shows the result in the main game area. Read the paytable or game information before changing the stake.</p><h2>Controls and round information</h2><p>Stake amount, mode and game-specific settings appear beside the play area. Recent results and fairness information remain available without leaving the game page.</p><h2>Open {name}</h2><p>Use the image or registration button to reach the approved Stake destination, then search for {name} in the casino lobby.</p><div class="inline-cta"><strong>{name}</strong><a href="{AFF}" rel="sponsored">{reg}</a></div></article><aside><a class="image-link" href="{AFF}" rel="sponsored"><img src="/assets/images/{slug}.webp" alt="{name} game cover" width="180" height="236"></a><h3>Game details</h3><p>Provider: {studio}</p><p>Category: {"Stake Originals" if studio=="Stake Originals" else "Casino game"}</p></aside></section></main>'''
    canonical=DOMAIN+path_for(locale,route)
    return f'''<!doctype html><html lang="{locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(meta)}"><link rel="canonical" href="{canonical}">{alt_links(route)}<link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta)}"><meta property="og:image" content="{DOMAIN}/assets/images/{slug}.webp"><script type="application/ld+json">{schema(locale,title,meta,route)}</script></head><body>{header(locale,route)}{body}<footer><div><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><p>Stake Casino access, games, sports and account information.</p></div></footer><div class="mobile-cta"><a href="{AFF}" rel="sponsored">{login}</a><a href="{AFF}" rel="sponsored">{reg}</a></div><script src="/assets/site.js" defer></script></body></html>'''

def geo_page(code,title,flag,angle):
    route=code
    canon=DOMAIN+f"/{code}/"
    h1=f"Stake Casino {title}: access, games and sportsbook"
    desc=f"Stake Casino information for {title}, with local search intent, product screenshots, account access, games, payments and sports coverage."
    local = "CAD and hockey" if code=="en-ca" else ("Australian sports and mobile access" if code=="en-au" else "US search intent and crypto access")
    body=f'''<main><section class="geo-hero"><div class="geo-flag">{flag_svg(flag)}</div><div><span class="eyebrow">{title.upper()}</span><h1>{h1}</h1><p>{desc}</p><a class="primary" href="{AFF}" rel="sponsored">Register</a></div>{image_link('/assets/screens/casino-lobby.webp','Stake Casino interface')}</section><section class="country-copy"><article><h2>Stake searches in {title}</h2><p>This page is written around {local}. It answers how people reach the product, which sections are visible, how the cashier is organised and where casino and sportsbook navigation differ.</p><h2>Casino and Stake Originals</h2><p>The casino catalogue separates Originals, slots, live tables, game shows and providers. Plinko, Mines, Dice and Crash have their own interfaces and remain among the most recognisable Stake games.</p>{image_link('/assets/screens/originals-grid.webp','Stake Originals product screen')}<h2>Sportsbook for {title}</h2><p>{angle}</p>{image_link('/assets/screens/sportsbook.webp','Stake sportsbook product screen')}<h2>Account access and payments</h2><p>Registration and login share the same header controls. Payment availability depends on the account region and the options shown in the cashier. The page avoids fixed claims that may change by region.</p></article><aside><h3>Stake sections</h3><a href="/en/casino/">Casino</a><a href="/en/originals/">Originals</a><a href="/en/sports/">Sportsbook</a><a href="/en/payments/">Payments</a><a href="{AFF}" rel="sponsored">Register</a></aside></section><section class="final-cta"><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><div><h2>Open Stake for {title}</h2><p>Continue through the approved partner destination.</p></div><a href="{AFF}" rel="sponsored">Register</a></section></main>'''
    return f'''<!doctype html><html lang="en-{flag.upper()}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{h1}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en-US" href="{DOMAIN}/en-us/"><link rel="alternate" hreflang="en-CA" href="{DOMAIN}/en-ca/"><link rel="alternate" hreflang="en-AU" href="{DOMAIN}/en-au/"><link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/"><link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css"><meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{DOMAIN}/assets/social-preview.png"><script type="application/ld+json">{schema('en',h1,desc,'')}</script></head><body>{header('en','')}{body}<footer><div><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><p>Stake Casino information for {title}.</p></div></footer><div class="mobile-cta"><a href="{AFF}" rel="sponsored">Log in</a><a href="{AFF}" rel="sponsored">Register</a></div><script src="/assets/site.js" defer></script></body></html>'''

def write_page(rel, html):
    locale = rel.split('/')[0]
    destination = TARGET_AFF if locale in ("de","pl","it") else EUROPE_AFF
    html = html.replace(EUROPE_AFF, destination)
    p=OUT/rel/"index.html"
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(html,encoding="utf-8")

for locale in locales:
    for route in route_data:
        write_page(path_for(locale,route).strip('/'),page(locale,route))
    for game in games:
        write_page(path_for(locale,'games/'+game[0]).strip('/'),game_page(locale,game))

for locale, rows in MONEY.items():
    for slug,title,desc in rows:
        write_page(path_for(locale,slug).strip('/'),money_page(locale,slug,title,desc))

write_page("en-us",geo_page("en-us","United States","us","The US page focuses on the way users search for Stake casino, crypto play and major league markets."))
write_page("en-ca",geo_page("en-ca","Canada","ca","The Canada page gives hockey and North American markets priority, with CAD context explained separately from crypto options."))
write_page("en-au",geo_page("en-au","Australia","au","The Australia page prioritises mobile use, racing, football codes, cricket and the sports navigation seen in the product."))

root='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="index,follow"><link rel="canonical" href="https://stakecasino.media/en/"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stake Casino</title><script>const supported=['ru','pl','en','pt','uk','hi','uz','kk','tg','de','it','es','tr','az','hy','ro-MD','fr'];const raw=(navigator.languages&&navigator.languages[0]||navigator.language||'en').toLowerCase();let lang=supported.find(x=>raw===x.toLowerCase()||raw.startsWith(x.toLowerCase()+'-'))||'en';location.replace('/'+lang+'/');</script><noscript><meta http-equiv="refresh" content="0;url=/en/"></noscript></head><body><a href="/en/">Stake Casino</a></body></html>'''
(OUT/"index.html").write_text(root,encoding="utf-8")

urls=[]
for locale in locales:
    for route in route_data: urls.append(DOMAIN+path_for(locale,route))
    for game in games: urls.append(DOMAIN+path_for(locale,'games/'+game[0]))
urls += [DOMAIN+'/en-us/',DOMAIN+'/en-ca/',DOMAIN+'/en-au/']
urls += [DOMAIN+path_for(locale,slug) for locale,rows in MONEY.items() for slug,title,desc in rows]
sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><changefreq>weekly</changefreq></url>\n' for u in urls)+'</urlset>'
(OUT/"sitemap.xml").write_text(sitemap,encoding="utf-8")
(OUT/"robots.txt").write_text('User-agent: *\nAllow: /\nSitemap: https://stakecasino.media/sitemap.xml\n',encoding="utf-8")

llms_txt = """# Stake Casino Media

> Independent informational resource about Stake Casino interfaces, account access, casino games, Stake Originals, sportsbook navigation, payments and regional availability. The site is not the operator of Stake and does not claim to be an official Stake domain.

## Primary English pages

- [English hub](https://stakecasino.media/en/): Main overview of casino, games, sportsbook and account access
- [United States](https://stakecasino.media/en-us/): Stake.us, social casino and US account context
- [Canada](https://stakecasino.media/en-ca/): Canadian casino, sportsbook, payments and mobile context
- [Australia](https://stakecasino.media/en-au/): Australian casino, sports and mobile context

## Product sections

- [Casino](https://stakecasino.media/en/casino/): Casino lobby, categories and game discovery
- [Slots](https://stakecasino.media/en/slots/): Slot catalogue, providers and game information
- [Live casino](https://stakecasino.media/en/live-casino/): Live tables, blackjack, roulette and game shows
- [Stake Originals](https://stakecasino.media/en/originals/): Plinko, Mines, Dice and Crash
- [Sportsbook](https://stakecasino.media/en/sports/): Pre-match and live markets, odds and bet slip
- [Login](https://stakecasino.media/en/login/): Account access and recovery
- [Registration](https://stakecasino.media/en/registration/): Account creation flow
- [Payments](https://stakecasino.media/en/payments/): Deposits, withdrawals and cashier information
- [Mobile access](https://stakecasino.media/en/app/): Mobile browser and supported access methods
- [Bonus information](https://stakecasino.media/en/bonus/): Promotion terms and account conditions
- [VIP](https://stakecasino.media/en/vip/): VIP levels and reward information

## Game guides

- [Plinko](https://stakecasino.media/en/games/plinko/): Board, risk and multiplier controls
- [Mines](https://stakecasino.media/en/games/mines/): Mine count, tile selection and cash-out
- [Dice](https://stakecasino.media/en/games/dice/): Target roll, probability and controls
- [Crash](https://stakecasino.media/en/games/crash/): Multiplier and cash-out mechanics
- [Blackjack](https://stakecasino.media/en/games/blackjack/): Rules and table interface
- [Roulette](https://stakecasino.media/en/games/roulette/): Wheel formats and betting layout

## Language hubs

- [Russian](https://stakecasino.media/ru/)
- [Polish](https://stakecasino.media/pl/)
- [Portuguese](https://stakecasino.media/pt/)
- [Ukrainian](https://stakecasino.media/uk/)
- [German](https://stakecasino.media/de/)
- [Italian](https://stakecasino.media/it/)
- [Spanish](https://stakecasino.media/es/)
- [French](https://stakecasino.media/fr/)
- [Turkish](https://stakecasino.media/tr/)

## Crawling resources

- [XML sitemap](https://stakecasino.media/sitemap.xml): Complete canonical URL inventory
- [Robots file](https://stakecasino.media/robots.txt): Crawler access rules
"""
(OUT/"llms.txt").write_text(llms_txt.strip()+"\n",encoding="utf-8")
(OUT/f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY,encoding="utf-8")
(OUT/"google9caaa3450099ab62.html").write_text("google-site-verification: google9caaa3450099ab62.html\n",encoding="utf-8")
(OUT/"BingSiteAuth.xml").write_text('<?xml version="1.0"?>\n<users>\n\t<user>0DE36A8DCEE7B75181435A6ED39F3AAC</user>\n</users>',encoding="utf-8")
(OUT/"yandex_c1ec74ce5347d84a.html").write_text('<html>\n    <head>\n        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">\n    </head>\n    <body>Verification: c1ec74ce5347d84a</body>\n</html>\n',encoding="utf-8")
not_found = page("en","")
not_found = re.sub(r'<link rel="canonical"[^>]*>', '', not_found, count=1)
not_found = re.sub(r'<title>.*?</title>', '<title>Page not found | Stake Casino</title>', not_found, count=1)
not_found = re.sub(r'<h1>.*?</h1>', '<h1>Page not found</h1>', not_found, count=1)
not_found = not_found.replace('<head>', '<head><meta name="robots" content="noindex,follow">', 1)
(OUT/"404.html").write_text(not_found,encoding="utf-8")
print(f"Generated {len(urls)} indexable pages")
