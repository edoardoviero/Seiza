#!/usr/bin/env python3
"""Generate Phase 4 static HTML for Seiza. Run from repo root."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://seiza.it"
SHEETS = "https://script.google.com/macros/s/AKfycbxfnvxC5p0JXsZn9rx-tcT07VfK2-KFIBqYz_9WMBTpiRKJe7eNh07LOTl1yfPhe1-t/exec"
CAL = "https://cal.boardy.ai/edoardovi"
LINKEDIN = "https://www.linkedin.com/company/weareseiza/"

IT = {
    "lang": "it",
    "home": "/",
    "companies": "/aziende/",
    "students": "/ragazzi/",
    "court": "/ragazzi/seizacourt/",
    "apply": "/candidatura/",
    "privacy": "/privacy/",
    "cookie": "/cookie/",
    "legal": "/note-legali/",
    "thanks_co": "/aziende/grazie/",
    "thanks_ap": "/candidatura/grazie/",
    "path_a": "Aziende",
    "path_b": "Ragazzi",
    "skip": "Vai al contenuto",
    "footer_line": "Troviamo luoghi dismessi, li riapriamo e ci formiamo i giovani, insieme alle imprese del territorio.",
    "apply_label": "Candidatura",
    "privacy_l": "Privacy",
    "cookie_l": "Cookie",
    "legal_l": "Note legali",
    "startup": "Seiza S.r.l. Società Benefit · Startup innovativa",
    "office": "Sede legale:",
    "vat": "P.IVA e C.F.:",
    "rea": "REA:",
}

EN = {
    "lang": "en",
    "home": "/en/",
    "companies": "/en/companies/",
    "students": "/en/students/",
    "court": "/en/students/seizacourt/",
    "apply": "/en/apply/",
    "privacy": "/en/privacy/",
    "cookie": "/en/cookies/",
    "legal": "/en/legal/",
    "thanks_co": "/en/companies/thanks/",
    "thanks_ap": "/en/apply/thanks/",
    "path_a": "Companies",
    "path_b": "Students",
    "skip": "Skip to content",
    "footer_line": "We find disused places, reopen them, and train young people there, together with local companies.",
    "apply_label": "Apply",
    "privacy_l": "Privacy",
    "cookie_l": "Cookies",
    "legal_l": "Legal notice",
    "startup": "Seiza S.r.l. Società Benefit · Innovative startup",
    "office": "Registered office:",
    "vat": "VAT and tax code:",
    "rea": "REA:",
}

PAIRS = {
    "/": "/en/",
    "/aziende/": "/en/companies/",
    "/ragazzi/": "/en/students/",
    "/ragazzi/seizacourt/": "/en/students/seizacourt/",
    "/candidatura/": "/en/apply/",
    "/privacy/": "/en/privacy/",
    "/cookie/": "/en/cookies/",
    "/note-legali/": "/en/legal/",
    "/aziende/grazie/": "/en/companies/thanks/",
    "/candidatura/grazie/": "/en/apply/thanks/",
}
for a, b in list(PAIRS.items()):
    PAIRS[b] = a


def confirm(text):
    return f'<p class="confirm"><span class="tag-c">TO CONFIRM</span>{text}</p>'


def legal_review(text="LEGAL REVIEW"):
    return f'<span class="confirm" style="display:inline-block;margin:0 0 0 8px;padding:2px 8px"><span class="tag-c" style="display:inline;margin:0">{text}</span></span>'


def logo(home, invert=False):
    src2 = "/assets/img/seiza-logotipo-nero2x.png" if invert else "/assets/img/seiza-logotipo-bianco2x.png"
    src4 = "/assets/img/seiza-logotipo-nero4x.png" if invert else "/assets/img/seiza-logotipo-bianco4x.png"
    return (
        f'<a class="brand" href="{home}" aria-label="Seiza">'
        f'<img src="{src2}" srcset="{src2} 2x, {src4} 4x" width="164" height="24" alt="Seiza">'
        f"</a>"
    )


def header(L, path, section):
    other = EN if L["lang"] == "it" else IT
    other_path = PAIRS[path]
    a_cur = ' aria-current="page"' if section == "companies" else ""
    b_cur = ' aria-current="page"' if section == "students" else ""
    it_cur = ' aria-current="page"' if L["lang"] == "it" else ""
    en_cur = ' aria-current="page"' if L["lang"] == "en" else ""
    it_href = path if L["lang"] == "it" else other_path
    en_href = path if L["lang"] == "en" else other_path
    return f"""<a class="skip" href="#contenuto">{L["skip"]}</a>
<header class="site-header">
  <div class="wrap bar">
    {logo(L["home"])}
    <div class="nav-end">
      <nav class="switch" aria-label="Percorso">
        <a href="{L["companies"]}"{a_cur}>{L["path_a"]}</a>
        <span class="sep" aria-hidden="true"></span>
        <a href="{L["students"]}"{b_cur}>{L["path_b"]}</a>
      </nav>
      <nav class="switch" aria-label="Lingua">
        <a href="{it_href}" hreflang="it" lang="it"{it_cur}>IT</a>
        <span class="sep" aria-hidden="true"></span>
        <a href="{en_href}" hreflang="en" lang="en"{en_cur}>EN</a>
      </nav>
    </div>
  </div>
</header>"""


def footer(L):
    ig = confirm("URL Instagram")
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p class="mono">SEIZA · SOCIETÀ BENEFIT</p>
    <p>{L["footer_line"]}</p>
    <div class="foot-links">
      <a href="{L["companies"]}">{L["path_a"]}</a>
      <a href="{L["students"]}">{L["path_b"]}</a>
      <a href="{L["court"]}">#SeizaCourt</a>
      <a href="{L["apply"]}">{L["apply_label"]}</a>
      <a href="{L["privacy"]}">{L["privacy_l"]}</a>
      <a href="{L["cookie"]}">{L["cookie_l"]}</a>
      <a href="{L["legal"]}">{L["legal_l"]}</a>
      <a href="{LINKEDIN}" rel="noopener">LinkedIn</a>
    </div>
    {ig}
    <div class="legal-mini">
      <p>{L["startup"]}</p>
      <p>{L["office"]} [TO CONFIRM: registered office, Bologna. Live site shows Via Aristotile Fioravanti 27, 40129 Bologna (BO)]</p>
      <p>{L["vat"]} [TO CONFIRM: P.IVA. Live site shows 04422631202]</p>
      <p>{L["rea"]} [TO CONFIRM: REA number]</p>
      <p>© 2027 Seiza S.r.l. Società Benefit</p>
    </div>
  </div>
</footer>"""


def head(L, path, title, desc, noindex=False):
    other = PAIRS[path]
    it = path if L["lang"] == "it" else other
    en = path if L["lang"] == "en" else other
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    canon = SITE + path
    return f"""<!DOCTYPE html>
<html lang="{L["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="it" href="{SITE + it}">
<link rel="alternate" hreflang="en" href="{SITE + en}">
<link rel="alternate" hreflang="x-default" href="{SITE + it}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:locale" content="{"it_IT" if L["lang"]=="it" else "en_GB"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/fonts.css">
<link rel="stylesheet" href="/assets/css/site.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Seiza S.r.l. Società Benefit","url":"https://seiza.it/","logo":"https://seiza.it/assets/img/seiza-logotipo-bianco2x.png","email":"edoardoviero@seiza.it"}}</script>
</head>"""


def space():
    return """<div class="space" aria-hidden="true"><canvas data-stars></canvas><div class="orbit a"></div><div class="orbit b"></div><div class="limb"></div></div>"""


def page(L, path, section, title, desc, body, extra_js="", sticky="", noindex=False):
    js = '<script src="/assets/js/site.js" defer></script>'
    if extra_js:
        js += f'\n<script src="{extra_js}" defer></script>'
    return f"""{head(L, path, title, desc, noindex)}
<body>
{header(L, path, section)}
<main id="contenuto">
{body}
</main>
{sticky}
{footer(L)}
{js}
</body>
</html>
"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", rel)


def landing(L):
    if L["lang"] == "it":
        title = "Seiza | Riapriamo luoghi dismessi e formiamo i giovani con le imprese"
        desc = "Seiza trova un luogo dismesso, lo riapre e ci tiene un percorso di formazione per giovani dai 18 ai 22 anni, insieme alle imprese del territorio."
        h1 = "Troviamo un luogo dismesso, lo riapriamo e ci formiamo i giovani. Insieme alle imprese del territorio."
        lead = "Un percorso per ragazzi dai 18 ai 22 anni, costruito con le aziende che lavorano qui."
        d1, h1d = "Sono un'azienda", "Conosci i giovani del tuo territorio."
        d2, h2d = "Sono un ragazzo", "#SeizaCourt: gratuito, 25 posti, dai 18 ai 22 anni."
        mono = "PRIME 10 IMPRESE FONDATRICI · ENTRO IL 20 GENNAIO 2027"
        below = "Le prime 10 imprese che scelgono Seiza diventano fondatrici."
        link = "Scopri come"
    else:
        title = "Seiza | We reopen disused places and train young people with local companies"
        desc = "Seiza finds a disused place, reopens it, and runs a training programme for young people aged 18-22 there, together with local companies."
        h1 = "We find a disused place, reopen it, and train young people there. Together with local companies."
        lead = "A programme for 18-22 year olds, built with the companies that work here."
        d1, h1d = "I'm a company", "Get to know the young people in your area."
        d2, h2d = "I'm a student", "#SeizaCourt: free, 25 places, ages 18-22."
        mono = "FIRST 10 FOUNDING COMPANIES · BY 20 JANUARY 2027"
        below = "The first 10 companies that choose Seiza become founding companies."
        link = "See how"
    body = f"""
<section class="hero hero-home" data-hero>
  {space()}
  <div class="wrap hero-copy wide">
    <p class="mono">SEIZA · SOCIETÀ BENEFIT</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
<nav class="doors" aria-label="{'Scegli il percorso' if L['lang']=='it' else 'Choose a path'}">
  <a class="door" href="{L["companies"]}">
    <div><p class="label">{d1}</p><p class="hint">{h1d}</p></div>
    <p class="go">{d1} →</p>
  </a>
  <a class="door" href="{L["students"]}">
    <div><p class="label">{d2}</p><p class="hint">{h2d}</p></div>
    <p class="go">{d2} →</p>
  </a>
</nav>
<section class="section">
  <div class="wrap">
    <p class="mono">{mono}</p>
    <p class="lead" style="margin-top:16px">{below} <a class="text-link" href="{L["companies"]}">{link} →</a></p>
  </div>
</section>
"""
    rel = "index.html" if L["lang"] == "it" else "en/index.html"
    write(rel, page(L, L["home"], "", title, desc, body))


def companies(L):
    it = L["lang"] == "it"
    title = "Seiza per le imprese | Conosci i giovani del tuo territorio" if it else "Seiza for companies | Get to know the young people in your area"
    desc = (
        "Diventa una delle prime 10 imprese fondatrici di Seiza entro il 20 gennaio 2027. Un percorso per giovani dai 18 ai 22 anni, fatto con le aziende del territorio. Da 49 € al mese, IVA esclusa."
        if it
        else "Become one of Seiza's first 10 founding companies by 20 January 2027. A programme for young people aged 18-22, run with local companies. From €49 a month, VAT excluded."
    )
    if it:
        figs = [
            ("53,8%", "A Vicenza, a novembre 2026, più di metà delle assunzioni previste era difficile da coprire.", "EXCELSIOR INFORMA VENETO · NOVEMBRE 2026 · VICENZA 53,8%, VENETO 51,9%"),
            ("53,9%", "Nel 2024, in media, il 53,9% delle assunzioni a Vicenza era difficile da coprire.", "CONFARTIGIANATO IMPRESE VICENZA SU DATI UNIONCAMERE-EXCELSIOR 2024"),
            ("5.186", "Nel 2025 sono partiti per l'estero 5.186 giovani veneti tra i 18 e i 34 anni. Il Veneto è la seconda regione d'Italia.", "CNEL, RAPPORTO GIOVANI 2026 · 9 DICEMBRE 2026"),
            ("circa 16 miliardi €", "Tra il 2011 e il 2025 il Veneto ha perso circa 16 miliardi di euro di capitale umano con l'emigrazione dei giovani.", "CNEL, RAPPORTO GIOVANI 2026 · 9 DICEMBRE 2026"),
        ]
        objections = [
            ("I budget sono chiusi.", "Si parte da 49 € al mese, meno di 2 € al giorno. Le imprese fondatrici hanno il prezzo bloccato e il 15% di sconto sull'annuale. Ricevi contratto e fattura per un servizio o una sponsorizzazione. Se vuoi partire dal 2027, parliamone in 15 minuti."),
            ("Fammi vedere prima i risultati.", "È giusto chiederlo. Oggi nessuna impresa ha ancora firmato, e lo scriviamo. Per questo esistono le imprese fondatrici: entrano per prime, con prezzo bloccato, 15% di sconto sull'annuale, il nome nel primo report di impatto e il primo voto sulle sfide dell'hackathon. I risultati li vedrai nel report."),
            ("Siete troppo giovani.", "Sì, siamo giovani. Per questo parliamo la lingua dei ragazzi dai 18 ai 22 anni. Seiza è una S.r.l. Società Benefit e startup innovativa, con tre fondatori: comunicazione, legale e progetto. Siamo stati selezionati al BCC Innovation Festival 2026."),
            ("Mi servono profili specifici.", "Non siamo un'agenzia di selezione e non promettiamo assunzioni. Ti facciamo conoscere 25 ragazzi del territorio mentre lavorano, propongono idee e si mettono alla prova. Con Pianeta puoi portare una tua sfida all'hackathon e vedere come la affrontano."),
            ("Ci pensiamo.", "Va bene. Il primo passo è una chiamata di 15 minuti, senza impegno. Tieni presente due cose: le condizioni per le fondatrici valgono fino al 20 gennaio 2027, e i posti da fondatrice sono 10."),
        ]
    else:
        figs = [
            ("53.8%", "In Vicenza, in November 2026, more than half of planned hires were hard to fill.", "EXCELSIOR INFORMA VENETO · NOVEMBER 2026 · VICENZA 53.8%, VENETO 51.9%"),
            ("53.9%", "In 2024, on average, 53.9% of hires in Vicenza were hard to fill.", "CONFARTIGIANATO IMPRESE VICENZA, UNIONCAMERE-EXCELSIOR 2024 DATA"),
            ("5,186", "In 2025, 5,186 young people aged 18-34 left Veneto to live abroad. Veneto ranks second in Italy.", "CNEL, RAPPORTO GIOVANI 2026 · 9 DECEMBER 2026"),
            ("about €16 billion", "Between 2011 and 2025, Veneto lost about €16 billion in human capital through youth emigration.", "CNEL, RAPPORTO GIOVANI 2026 · 9 DECEMBER 2026"),
        ]
        objections = [
            ("Our budgets are closed.", "Plans start at €49 a month, less than €2 a day. Founding companies get a locked price and 15% off the annual price. You receive a contract and an invoice for a service or a sponsorship. If you want to start in 2027, let's talk for 15 minutes."),
            ("Show me results first.", "Fair question. No company has signed yet, and we say so. That is why founding companies exist: they come in first, with a locked price, 15% off the annual price, their name in the first impact report and the first vote on the hackathon challenges. You will see the results in that report."),
            ("You're too young.", "Yes, we are young. That is why we speak the language of 18-22 year olds. Seiza is an S.r.l. Società Benefit and an innovative startup, with three founders covering communication, legal and project work. We were selected for BCC Innovation Festival 2026."),
            ("I need specific profiles.", "We are not a recruitment agency and we do not promise hires. We introduce you to 25 local young people while they work, pitch ideas and test themselves. With Pianeta you can bring your own challenge to the hackathon and see how they tackle it."),
            ("We'll think about it.", "That's fine. The first step is a 15-minute call, with no commitment. Keep two things in mind: founding terms last until 20 January 2027, and there are 10 founding places."),
        ]

    fig_html = "\n".join(
        f'<article class="figure"><b>{a}</b><p>{b}</p><p class="src">{c}</p></article>' for a, b, c in figs
    )
    acc = []
    for i, (q, a) in enumerate(objections, 1):
        extra = legal_review() if i == 4 else ""
        acc.append(
            f'<div class="acc-item"><button type="button" class="acc-btn" aria-expanded="false" aria-controls="ob{i}" id="obbtn{i}"><span>"{q}"</span><span class="pm" aria-hidden="true">+</span></button><div class="acc-panel" id="ob{i}" hidden><p>{a}{extra}</p></div></div>'
        )

    if it:
        hero_k, h1 = "PER LE IMPRESE", "Conosci i giovani del tuo territorio prima di averne bisogno."
        hero_p = "Seiza trova un luogo dismesso, lo riapriamo e ci teniamo un percorso di formazione per ragazzi dai 18 ai 22 anni, insieme alle imprese del territorio."
        founding = "PRIME 10 IMPRESE FONDATRICI · ENTRO IL 20 GENNAIO 2027"
        book, see = "Prenota 15 minuti", "Vedi i livelli"
        p_k, p_h = "01 / IL PROBLEMA", "Trovare persone è diventato difficile. E molti giovani partono."
        cna = "Dossier CNA Unimpresa Treviso, «Trasformare il territorio in un luogo attrattivo per le nuove generazioni», aprile 2026. Riguarda la provincia di Treviso e non è pubblico. Proposta, se citabile: Anche a Treviso le associazioni di impresa chiedono di rimettere in uso gli edifici pubblici vuoti per i giovani sotto i 35 anni."
        talent = "I giovani di qui hanno talento. Spesso non trovano un posto dove metterlo alla prova."
        h_k, h_h = "02 / COME FUNZIONA", "Un processo in tre passi. Ripetibile."
        steps = [
            ("01 · Troviamo un luogo dismesso", "Cerchiamo spazi che oggi non usa nessuno e che possono tornare utili al territorio."),
            ("02 · Lo riapriamo", "Lo rimettiamo in funzione come luogo di formazione per i giovani."),
            ("03 · Formiamo i giovani con le imprese", "Per nove sabati, ragazzi dai 18 ai 22 anni lavorano su sé stessi, sulla squadra e sull'impresa. Le imprese del territorio entrano nel percorso e li conoscono."),
        ]
        f_k, f_h = "03 / IMPRESE FONDATRICI", "Le prime 10 imprese diventano fondatrici."
        honest = "Nessuna impresa ha ancora firmato. Per questo le prime 10 hanno un ruolo diverso: fondano Seiza insieme a noi."
        get_f = ["Prezzo bloccato.", "15% di sconto sul prezzo annuale.", "Il nome nel primo report di impatto.", "Il primo voto sulle sfide dell'hackathon."]
        maxl = "MASSIMO 10 IMPRESE · ENTRO IL 20 GENNAIO 2027"
        get_y_t = "Cosa ottieni"
        get_y = [
            "Conosci ragazzi dai 18 ai 22 anni del territorio, durante il percorso e all'hackathon.",
            "Puoi portare una tua sfida all'hackathon (livello Pianeta).",
            "Ricevi aggiornamenti mensili sul percorso.",
            "Hai un voto sulle sfide e sui temi.",
        ]
        pay_t, pay = "Come funziona il pagamento", "L'adesione è un servizio o una sponsorizzazione, con contratto e fattura. Ogni livello dice cosa comprende."
        pr_k, pr_h = "04 / LIVELLI", "Quattro livelli. Prezzi chiari."
        sw_a, sw_m, vat = "Annuale fondatori (-15%)", "Mensile", "PREZZI IVA ESCLUSA"
        choose = "Scegli"
        rec, mx = "CONSIGLIATO", "MAX 10 IMPRESE"
        tiers = [
            ("Meteora", "49 €/mese", "499 €/anno", "meno di 2 € al giorno", "Badge digitale, aggiornamento mensile, un voto sulle sfide e sui temi", ""),
            ("Cometa", "99 €/mese", "1.009 €/anno", "meno di 4 € al giorno", "Tutto Meteora, demo day per 2 persone, kit di comunicazione ESG", ""),
            ("Luna", "249 €/mese", "2.539 €/anno", "meno di 9 € al giorno", "Tutto Cometa, nome nella pagina partner, un incontro tra i ragazzi e i tuoi dipendenti, report annuale di impatto", rec),
            ("Pianeta", "499 €/mese", "5.089 €/anno", "meno di 17 € al giorno", "Tutto Luna, ragazzi nella tua azienda oppure la tua sfida all'hackathon, posto riservato agli eventi", mx),
        ]
        big_k, big = "PARTNERSHIP BIENNALI", "Partnership di due anni, da 12.000 €. Parliamone."
        talk = "Parliamone"
        join_t = "Come aderire"
        join = ["Scegli il livello.", "Scrivici o prenota 15 minuti.", "Ricevi contratto e fattura."]
        nopay = "Nessun pagamento online. Prima ci sentiamo."
        who_k, who_h = "05 / CHI C'È DIETRO", "Chi c'è dietro Seiza."
        who = "Seiza S.r.l. Società Benefit, startup innovativa, fondata il 16 novembre 2026, con sede a Bologna. I fondatori: Edoardo Viero, Marta Basso, Stefano Toro. Per le imprese: Riccardo Vitella."
        press_k = "IL FONDATORE SU..."
        bcc = "SELEZIONATA AL BCC INNOVATION FESTIVAL 2026"
        faq_k, faq_h = "06 / DOMANDE FREQUENTI", "Le domande che ci fanno le imprese."
        c_k, c_h = "07 / PARLIAMONE", "Parliamone in 15 minuti."
        c_p = "Dicci chi sei. Ti richiamiamo noi, oppure scegli tu l'orario."
        labels = {
            "az": "Nome azienda",
            "nm": "Nome e ruolo",
            "em": "Email",
            "ph": "Telefono (facoltativo)",
            "lv": "Livello di interesse",
            "ms": "Messaggio (facoltativo)",
            "opts": ["Meteora", "Cometa", "Luna", "Pianeta", "Partnership biennale", "Non so ancora"],
            "cons": "Ho letto l'<a href=\"/privacy/\">informativa privacy</a> e acconsento al trattamento dei miei dati per essere ricontattato.",
            "send": "Invia la richiesta",
            "or": "Oppure",
            "mail": "Scrivi a sales@seiza.it",
        }
        th = ["Livello", "Prezzo", "Al giorno", "Cosa comprende", ""]
        sticky_l = "Prenota 15 minuti"
    else:
        hero_k, h1 = "FOR COMPANIES", "Get to know the young people in your area before you need them."
        hero_p = "Seiza finds a disused place, reopens it, and runs a training programme for 18-22 year olds there, together with local companies."
        founding = "FIRST 10 FOUNDING COMPANIES · BY 20 JANUARY 2027"
        book, see = "Book 15 minutes", "See the plans"
        p_k, p_h = "01 / THE PROBLEM", "Finding people has become hard. And many young people leave."
        cna = "CNA Unimpresa Treviso dossier, April 2026. It covers Treviso province and is not public. Proposed line, if citable: In Treviso too, business associations are asking for empty public buildings to be put back to use for people under 35."
        talent = "Local young people have talent. Often they just lack a place to put it to the test."
        h_k, h_h = "02 / HOW IT WORKS", "A three-step process. Repeatable."
        steps = [
            ("01 · We find a disused place", "We look for spaces nobody uses today that can be useful to the area again."),
            ("02 · We reopen it", "We bring it back to life as a place where young people train."),
            ("03 · We train young people with local companies", "For nine Saturdays, 18-22 year olds work on themselves, on teamwork and on business. Local companies join the programme and get to know them."),
        ]
        f_k, f_h = "03 / FOUNDING COMPANIES", "The first 10 companies become founding companies."
        honest = "No company has signed yet. That is why the first 10 get a different role: they found Seiza with us."
        get_f = ["A locked price.", "15% off the annual price.", "Their name in the first impact report.", "The first vote on the hackathon challenges."]
        maxl = "MAXIMUM 10 COMPANIES · BY 20 JANUARY 2027"
        get_y_t = "What you get"
        get_y = [
            "You meet young people aged 18-22 from your area, during the programme and at the hackathon.",
            "You can bring your own challenge to the hackathon (Pianeta plan).",
            "You get monthly updates on the programme.",
            "You get a vote on challenges and themes.",
        ]
        pay_t, pay = "How payment works", "Joining is a service or a sponsorship, with a contract and an invoice. Each plan says what it includes."
        pr_k, pr_h = "04 / PLANS", "Four plans. Clear prices."
        sw_a, sw_m, vat = "Annual founding (-15%)", "Monthly", "PRICES EXCLUDE VAT"
        choose = "Choose"
        rec, mx = "RECOMMENDED", "MAX 10 COMPANIES"
        tiers = [
            ("Meteora", "€49/month", "€499/year", "less than €2 a day", "Digital badge, monthly update, one vote on challenges and themes", ""),
            ("Cometa", "€99/month", "€1,009/year", "less than €4 a day", "Everything in Meteora, demo day for 2 people, ESG communication kit", ""),
            ("Luna", "€249/month", "€2,539/year", "less than €9 a day", "Everything in Cometa, your name on the partner page, a meeting between the young people and your employees, annual impact report", rec),
            ("Pianeta", "€499/month", "€5,089/year", "less than €17 a day", "Everything in Luna, young people in your company or your challenge at the hackathon, reserved seat at events", mx),
        ]
        big_k, big = "TWO-YEAR PARTNERSHIPS", "Two-year partnerships, from €12,000. Let's talk."
        talk = "Let's talk"
        join_t = "How to join"
        join = ["Choose your plan.", "Write to us or book 15 minutes.", "Receive the contract and invoice."]
        nopay = "No online payment. We talk first."
        who_k, who_h = "05 / WHO IS BEHIND SEIZA", "Who is behind Seiza."
        who = "Seiza S.r.l. Società Benefit, an innovative startup, founded on 16 November 2026 and based in Bologna. Founders: Edoardo Viero, Marta Basso, Stefano Toro. For companies: Riccardo Vitella."
        press_k = "THE FOUNDER IN..."
        bcc = "SELECTED FOR BCC INNOVATION FESTIVAL 2026"
        faq_k, faq_h = "06 / COMMON QUESTIONS", "The questions companies ask us."
        c_k, c_h = "07 / LET'S TALK", "Let's talk for 15 minutes."
        c_p = "Tell us who you are. We'll call you back, or you pick a time."
        labels = {
            "az": "Company name",
            "nm": "Name and role",
            "em": "Email",
            "ph": "Phone (optional)",
            "lv": "Plan of interest",
            "ms": "Message (optional)",
            "opts": ["Meteora", "Cometa", "Luna", "Pianeta", "Two-year partnership", "Not sure yet"],
            "cons": "I have read the <a href=\"/en/privacy/\">privacy policy</a> and agree to my data being used so you can contact me.",
            "send": "Send request",
            "or": "Or",
            "mail": "Write to sales@seiza.it",
        }
        th = ["Plan", "Price", "Per day", "What it includes", ""]
        sticky_l = "Book 15 minutes"

    steps_html = "\n".join(f'<article class="step"><p class="n">{n.split(" · ")[0]}</p><h3>{n.split(" · ",1)[1]}</h3><p>{p}</p></article>' for n, p in steps)
    rows = []
    for name, monthly, annual, day, inc, tag in tiers:
        rec_cls = " rec" if tag == rec else ""
        tag_html = f'<span class="tag">{tag}</span>' if tag else ""
        lr = legal_review() if name == "Pianeta" else ""
        rows.append(
            f'<tr class="{rec_cls.strip()}"><td class="tier">{name}{tag_html}</td>'
            f'<td><div class="amt" data-price-annual>{annual}</div><div class="amt" data-price-monthly hidden>{monthly}</div><div class="day">{day}</div></td>'
            f'<td class="includes">{inc}{lr}</td>'
            f'<td><a class="btn small" href="#contatto" data-plan="{name}">{choose} {name}</a></td></tr>'
        )
    opts = "".join(f'<option value="{o}">{o}</option>' for o in labels["opts"])
    get_y_html = "".join(
        f"<li>{x}{legal_review() if i==0 else ''}</li>" for i, x in enumerate(get_y)
    )
    body = f"""
<section class="hero" data-hero>
  {space()}
  <div class="wrap hero-copy wide">
    <p class="mono">{hero_k}</p>
    <h1>{h1}</h1>
    <p class="lead">{hero_p}</p>
    <p class="mono founding-line">{founding}</p>
    <div class="actions">
      <a class="btn primary" href="{CAL}" rel="noopener">{book}</a>
      <a class="text-link" href="#livelli">{see} ↓</a>
    </div>
  </div>
</section>
<section class="section" id="problema">
  <div class="wrap">
    <p class="mono kicker">{p_k}</p>
    <h2>{p_h}</h2>
    <div class="figures">{fig_html}</div>
    {confirm("[TO CONFIRM: public citation + Vicenza vs Treviso fit] " + cna)}
    <p class="src">CNA UNIMPRESA TREVISO · {"APRILE 2026" if it else "APRIL 2026"}</p>
    <p class="intro" style="margin-top:32px">{talent}</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{h_k}</p>
    <h2>{h_h}</h2>
    <div class="steps">{steps_html}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{f_k}</p>
    <h2>{f_h}</h2>
    <p class="intro">{honest}</p>
    <div class="split-2">
      <div>
        <h3>{"Cosa hanno le imprese fondatrici" if it else "What founding companies get"}</h3>
        <ul class="ruled">{"".join(f"<li>{x}</li>" for x in get_f)}</ul>
        <p class="mono" style="margin-top:16px">{maxl}</p>
      </div>
      <div>
        <h3>{get_y_t}</h3>
        <ul class="ruled">{get_y_html}</ul>
        <h3 style="margin-top:28px">{pay_t}</h3>
        <p class="intro">{pay}</p>
      </div>
    </div>
    <div class="actions"><a class="btn primary" href="{CAL}" rel="noopener">{book}</a></div>
  </div>
</section>
<section class="section invert" id="livelli" data-pricing>
  <div class="wrap">
    <p class="mono kicker">{pr_k}</p>
    <h2>{pr_h}</h2>
    <div class="toggle" role="group" aria-label="{sw_a} / {sw_m}">
      <button type="button" data-billing="annual" aria-pressed="true">{sw_a}</button>
      <button type="button" data-billing="monthly" aria-pressed="false">{sw_m}</button>
    </div>
    <p class="mono">{vat}</p>
    <table class="price-table">
      <thead><tr><th>{th[0]}</th><th>{th[1]}</th><th>{th[3]}</th><th></th></tr></thead>
      <tbody>
        {"".join(rows)}
      </tbody>
    </table>
    <div class="enterprise">
      <p class="mono">{big_k}</p>
      <p>{big}</p>
      {confirm("[TO CONFIRM: tiers & prices]")}
      <a class="text-link" href="#contatto">{talk} →</a>
    </div>
    <div class="join">
      <h3>{join_t}</h3>
      <ol>{"".join(f"<li>{x}</li>" for x in join)}</ol>
      <p>{nopay}</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{who_k}</p>
    <h2>{who_h}</h2>
    <p class="intro">{who}</p>
    <p class="mono">{press_k}</p>
    <p class="press">StartupItalia · Il Giornale di Vicenza · VicenzaReport · ViPiù · Radio 24</p>
    {confirm("[TO CONFIRM: Radio 24 episode + TEDxPadova]")}
    <p class="mono">{bcc}</p>
    {confirm("[TO CONFIRM: logo approval. Text only until written approval]")}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{faq_k}</p>
    <h2>{faq_h}</h2>
    <div class="acc" data-acc>
      {"".join(acc)}
    </div>
  </div>
</section>
<section class="section" id="contatto">
  <div class="wrap">
    <p class="mono kicker">{c_k}</p>
    <h2>{c_h}</h2>
    <p class="intro">{c_p}</p>
    {confirm("[TO CONFIRM: where company leads should arrive]")}
    <form class="form" id="company-form" data-endpoint="{SHEETS}" data-thanks="{L["thanks_co"]}" novalidate>
      <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <div class="field"><label for="azienda">{labels["az"]} *</label><input id="azienda" name="azienda" required autocomplete="organization"></div>
      <div class="field"><label for="nome">{labels["nm"]} *</label><input id="nome" name="nome" required autocomplete="name"></div>
      <div class="field"><label for="email">{labels["em"]} *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div class="field"><label for="telefono">{labels["ph"]}</label><input id="telefono" name="telefono" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="livello">{labels["lv"]}</label><select id="livello" name="livello">{opts}</select></div>
      <div class="field"><label for="messaggio">{labels["ms"]}</label><textarea id="messaggio" name="messaggio"></textarea></div>
      <label class="check"><input type="checkbox" name="consenso"> <span>{labels["cons"]} *</span></label>
      <p class="form-msg" id="company-msg" role="status"></p>
      <button class="btn primary" type="submit">{labels["send"]}</button>
    </form>
    <p class="mono" style="margin-top:36px">{labels["or"]}</p>
    <div class="actions">
      <a class="btn" href="{CAL}" rel="noopener">{book}</a>
      <a class="text-link" href="mailto:sales@seiza.it">{labels["mail"]}</a>
    </div>
  </div>
</section>
"""
    sticky = f'<div class="sticky-cta" data-sticky><a class="btn primary" href="{CAL}" rel="noopener">{sticky_l}</a></div>'
    rel = "aziende/index.html" if it else "en/companies/index.html"
    write(rel, page(L, L["companies"], "companies", title, desc, body, sticky=sticky))


def students(L):
    it = L["lang"] == "it"
    title = "Seiza per i ragazzi | #SeizaCourt, gratuito, dai 18 ai 22 anni" if it else "Seiza for students | #SeizaCourt, free, ages 18-22"
    desc = (
        "#SeizaCourt: nove sabati mattina gratuiti per 25 ragazzi dai 18 ai 22 anni. Competenze personali, di squadra e imprenditoriali, poi un hackathon."
        if it
        else "#SeizaCourt: nine free Saturday mornings for 25 young people aged 18-22. Personal, team and business skills, then a hackathon."
    )
    if it:
        body_bits = dict(
            k="PER I RAGAZZI",
            h1="Nove sabati gratuiti per capire cosa sai fare e costruire un progetto.",
            lead="#SeizaCourt è il percorso di Seiza per 25 ragazzi dai 18 ai 22 anni. Lavori su di te, sulla squadra e sull'impresa, con ragazzi come te e con le imprese del territorio.",
            meta="GRATUITO · 25 POSTI · 18-22 ANNI",
            apply="Candidati",
            more="Scopri #SeizaCourt",
            p_k="01 / IL PERCORSO",
            p_h="Nove sabati mattina, dalle 9:00 alle 13:00.",
            items=["<strong>5 mattine</strong> su competenze personali e di squadra.", "<strong>4 mattine</strong> su competenze imprenditoriali.", "Alla fine, un <strong>hackathon</strong> in un weekend tra fine maggio e inizio giugno."],
            d_k="02 / DATE", d_h="Quando.",
            dates="2027: [TO CONFIRM: final 2027 dates]. Date indicate nei documenti di progetto: sabato 9 e 23 gennaio, 6 e 20 febbraio, 6 e 20 marzo, 3 e 17 aprile, 15 maggio.",
            w_k="03 / DOVE", w_h="Dove.",
            c_k="04 / COSTO", c_h="Quanto costa.",
            cost="Niente. Il percorso è gratuito per chi partecipa.",
            a_k="05 / DOPO", a_h="Cosa ti porti a casa.",
            after=["Conosci le imprese del territorio che seguono il percorso.", "Scrivi un business plan che puoi usare per Erasmus for Young Entrepreneurs."],
            allc="Scopri tutto #SeizaCourt",
            how="Come candidarti.",
            status="STATO CANDIDATURE:",
            who="CON CHI LAVORIAMO",
        )
    else:
        body_bits = dict(
            k="FOR STUDENTS",
            h1="Nine free Saturdays to find out what you're good at and build a project.",
            lead="#SeizaCourt is Seiza's programme for 25 young people aged 18-22. You work on yourself, on teamwork and on business, with people your age and with local companies.",
            meta="FREE · 25 PLACES · AGES 18-22",
            apply="Apply",
            more="Discover #SeizaCourt",
            p_k="01 / THE PROGRAMME",
            p_h="Nine Saturday mornings, 9:00 to 13:00.",
            items=["<strong>5 mornings</strong> on personal and team skills.", "<strong>4 mornings</strong> on business skills.", "At the end, a <strong>hackathon</strong> weekend between late May and early June."],
            d_k="02 / DATES", d_h="When.",
            dates="2027: [TO CONFIRM: final 2027 dates]. Dates in the project documents: Saturday 9 and 23 January, 6 and 20 February, 6 and 20 March, 3 and 17 April, 15 May.",
            w_k="03 / WHERE", w_h="Where.",
            c_k="04 / COST", c_h="What does it cost?",
            cost="Nothing. The programme is free for participants.",
            a_k="05 / AFTER", a_h="What you take home.",
            after=["You meet the local companies that follow the programme.", "You write a business plan you can use for Erasmus for Young Entrepreneurs."],
            allc="See all of #SeizaCourt",
            how="How to apply.",
            status="APPLICATIONS:",
            who="WHO WE WORK WITH",
        )
    b = body_bits
    body = f"""
<section class="hero" data-hero>
  {space()}
  <div class="wrap hero-copy wide">
    <p class="mono">{b["k"]}</p>
    <h1>{b["h1"]}</h1>
    <p class="lead">{b["lead"]}</p>
    <p class="mono founding-line">{b["meta"]}</p>
    {confirm("[TO CONFIRM: open / closed / waitlist. If closed: closed label. If waitlist: waiting list label]")}
    <div class="actions">
      <a class="btn primary" href="{L["apply"]}">{b["apply"]}</a>
      <a class="text-link" href="#percorso">{b["more"]} ↓</a>
    </div>
  </div>
</section>
<section class="section" id="percorso">
  <div class="wrap">
    <p class="mono kicker">{b["p_k"]}</p>
    <h2>{b["p_h"]}</h2>
    <ul class="ruled">{"".join(f"<li>{x}</li>" for x in b["items"])}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{b["d_k"]}</p>
    <h2>{b["d_h"]}</h2>
    {confirm(b["dates"])}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{b["w_k"]}</p>
    <h2>{b["w_h"]}</h2>
    {confirm("[TO CONFIRM: venue]")}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{b["c_k"]}</p>
    <h2>{b["c_h"]}</h2>
    <p class="intro">{b["cost"]}</p>
    {confirm("[TO CONFIRM: partner attribution wording, who makes it possible]")}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{b["a_k"]}</p>
    <h2>{b["a_h"]}</h2>
    <ul class="ruled"><li>{b["after"][0]} {legal_review()}</li><li>{b["after"][1]}</li></ul>
    <div class="actions"><a class="btn" href="{L["court"]}">{b["allc"]} →</a></div>
    <h2 style="margin-top:56px">{b["how"]}</h2>
    <p class="mono">{b["status"]} [TO CONFIRM: open / closed / waitlist]</p>
    <div class="actions"><a class="btn primary" href="{L["apply"]}">{b["apply"]}</a></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{b["who"]}</p>
    {confirm("[TO CONFIRM: exact wording crediting territorial partners without implying Seiza owns any station or received any grant]")}
  </div>
</section>
"""
    rel = "ragazzi/index.html" if it else "en/students/index.html"
    write(rel, page(L, L["students"], "students", title, desc, body))


def court(L):
    it = L["lang"] == "it"
    title = "#SeizaCourt | Nove sabati gratuiti per ragazzi dai 18 ai 22 anni" if it else "#SeizaCourt | Nine free Saturdays for 18-22 year olds"
    desc = (
        "Il programma completo di #SeizaCourt: nove sabati mattina, un hackathon, le imprese del territorio e un business plan per Erasmus for Young Entrepreneurs. Gratuito, 25 posti."
        if it
        else "The full #SeizaCourt programme: nine Saturday mornings, a hackathon, local companies and a business plan for Erasmus for Young Entrepreneurs. Free, 25 places."
    )
    if it:
        lead = "Nove sabati mattina per metterti alla prova, lavorare in squadra e costruire un progetto. Gratuito, per 25 ragazzi dai 18 ai 22 anni."
        facts = [("25", "POSTI"), ("0 €", "GRATUITO"), ("9", "SABATI"), ("9:00-13:00", "ORARIO")]
        apply = "Candidati"
        pk, ph = "01 / PROGRAMMA", "Le nove mattine."
        g1, g2 = "Competenze personali e di squadra", "Competenze imprenditoriali"
        dk, when, time, where = "02 / DATE E LUOGO", "Quando", "Orario", "Dove"
        hk, hh = "03 / HACKATHON", "Il weekend finale."
        hp = "Tra fine maggio e inizio giugno ti metti alla prova in un hackathon di due giorni, in squadra, su sfide concrete. Le imprese fondatrici votano per prime le sfide."
        ak, ah = "04 / DOPO", "E dopo?"
        after = ["Conosci le imprese del territorio.", "Hai un business plan che puoi usare per Erasmus for Young Entrepreneurs."]
        wk, wh = "05 / CHI PUÒ PARTECIPARE", "Per chi è."
        who = ["Hai tra i 18 e i 22 anni.", "Puoi esserci a tutti e 9 i sabati.", "Hai voglia di metterti in gioco."]
        fk, faqs = "06 / DOMANDE", [
            ("Quanto costa?", "Niente. È gratuito."),
            ("Quanti posti ci sono?", "25."),
            ("Devo avere già un'idea di impresa?", "No. Le prime mattine servono proprio a capire cosa sai fare."),
            ("Posso saltare qualche sabato?", "Il percorso funziona se ci sei. Se sai già che mancherai a due o più mattine, lascia il posto a chi può farlo tutto."),
            ("Quando sono le date?", "[TO CONFIRM: final 2027 dates]"),
            ("Dove si svolge?", "[TO CONFIRM: venue]"),
            ("Come mi candido?", "Dal modulo di candidatura. STATO: [TO CONFIRM: open / closed / waitlist]"),
        ]
        apply2 = "Candidati a #SeizaCourt"
        confirm_m = "[TO CONFIRM: titolo e contenuto della mattina]"
    else:
        lead = "Nine Saturday mornings to test yourself, work as a team and build a project. Free, for 25 young people aged 18-22."
        facts = [("25", "PLACES"), ("FREE", "COST"), ("9", "SATURDAYS"), ("9:00-13:00", "TIME")]
        apply = "Apply"
        pk, ph = "01 / PROGRAMME", "The nine mornings."
        g1, g2 = "Personal and team skills", "Business skills"
        dk, when, time, where = "02 / DATES AND PLACE", "When", "Time", "Where"
        hk, hh = "03 / HACKATHON", "The final weekend."
        hp = "Between late May and early June you take on a two-day hackathon, in teams, on real challenges. Founding companies vote first on the challenges."
        ak, ah = "04 / AFTER", "And then?"
        after = ["You meet local companies.", "You have a business plan you can use for Erasmus for Young Entrepreneurs."]
        wk, wh = "05 / WHO CAN TAKE PART", "Who it is for."
        who = ["You are 18 to 22.", "You can make all 9 Saturdays.", "You want to put yourself to the test."]
        fk, faqs = "06 / QUESTIONS", [
            ("How much does it cost?", "Nothing. It's free."),
            ("How many places are there?", "25."),
            ("Do I need a business idea already?", "No. The first mornings are there to help you find out what you're good at."),
            ("Can I miss a Saturday?", "The programme works if you're there. If you already know you'll miss two or more mornings, leave the place to someone who can do all of it."),
            ("When are the dates?", "[TO CONFIRM: final 2027 dates]"),
            ("Where does it take place?", "[TO CONFIRM: venue]"),
            ("How do I apply?", "Through the application form. STATUS: [TO CONFIRM: open / closed / waitlist]"),
        ]
        apply2 = "Apply to #SeizaCourt"
        confirm_m = "[TO CONFIRM: title and content of the morning]"

    mornings = []
    for i in range(1, 10):
        cat = g1 if i <= 5 else g2
        mornings.append(f'<article class="morning"><p class="n">{i:02d}</p><h3>{cat}</h3>{confirm(confirm_m)}</article>')
    faq_html = []
    for i, (q, a) in enumerate(faqs, 1):
        faq_html.append(
            f'<div class="acc-item"><button type="button" class="acc-btn" aria-expanded="false" aria-controls="fq{i}" id="fqbtn{i}"><span>{q}</span><span class="pm" aria-hidden="true">+</span></button><div class="acc-panel" id="fq{i}" hidden><p>{a}</p></div></div>'
        )
    facts_html = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in facts)
    body = f"""
<section class="page-hero">
  {space()}
  <div class="wrap" style="position:relative;z-index:1">
    <p class="mono">#SEIZACOURT · SEIZA</p>
    <h1>#SeizaCourt</h1>
    <p class="lead">{lead}</p>
    <p class="mono founding-line">{"25 POSTI · GRATUITO · 9 SABATI · 9:00-13:00" if it else "25 PLACES · FREE · 9 SATURDAYS · 9:00-13:00"}</p>
    {confirm("[TO CONFIRM: open / closed / waitlist]")}
    <div class="actions"><a class="btn primary" href="{L["apply"]}">{apply}</a></div>
  </div>
</section>
<div class="wrap"><div class="facts">{facts_html}</div></div>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{pk}</p>
    <h2>{ph}</h2>
    <p class="mono">{g1}</p>
    <div class="mornings">{"".join(mornings[:5])}</div>
    <p class="mono" style="margin-top:36px">{g2}</p>
    <div class="mornings">{"".join(mornings[5:])}</div>
  </div>
</section>
<section class="section invert">
  <div class="wrap">
    <p class="mono kicker">{dk}</p>
    <table class="price-table">
      <thead><tr><th>{when}</th><th>{time}</th><th>{where}</th></tr></thead>
      <tbody><tr><td>{confirm("[TO CONFIRM: final 2027 dates]")}</td><td>9:00-13:00</td><td>{confirm("[TO CONFIRM: venue]")}</td></tr></tbody>
    </table>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{hk}</p>
    <h2>{hh}</h2>
    <p class="intro">{hp}</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{ak}</p>
    <h2>{ah}</h2>
    <ul class="ruled"><li>{after[0]} {legal_review()}</li><li>{after[1]}</li></ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{wk}</p>
    <h2>{wh}</h2>
    <ul class="ruled">{"".join(f"<li>{x}</li>" for x in who)}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <p class="mono kicker">{fk}</p>
    <div class="acc" data-acc>{"".join(faq_html)}</div>
    <div class="actions"><a class="btn primary" href="{L["apply"]}">{apply2}</a></div>
    {confirm("[TO CONFIRM: exact wording crediting territorial partners without implying Seiza owns any station or received any grant]")}
  </div>
</section>
"""
    rel = "ragazzi/seizacourt/index.html" if it else "en/students/seizacourt/index.html"
    write(rel, page(L, L["court"], "students", title, desc, body))


COMUNI = [
    "Asiago", "Bassano del Grappa", "Cartigliano", "Cassola", "Colceresa", "Enego", "Forza", "Gallio",
    "Lusiana Conco", "Marostica", "Mussolente", "Nove", "Pianezze", "Pove del Grappa", "Roana",
    "Romano d'Ezzelino", "Rosà", "Rossano Veneto", "Rotzo", "Schiavon", "Solagna", "Tezze sul Brenta",
    "Valbrenta", "Altro",
]


def q_block(qid, n, typ, req, label, plain, sheet, inner, chap):
    req_s = "true" if req else "false"
    return f'<div class="q" data-q="{qid}" data-type="{typ}" data-req="{req_s}" data-plain="{plain}" data-sheet="{sheet}" data-chap-id="{chap}" hidden><p class="progress" data-meta></p>{inner}<div class="actions"><button type="button" class="btn primary" data-go="next">Avanti</button><button type="button" class="btn" data-go="back">Indietro</button></div></div>'


def apply_page(L):
    it = L["lang"] == "it"
    title = "Candidati a #SeizaCourt | Seiza" if it else "Apply to #SeizaCourt | Seiza"
    desc = (
        "Candidati a #SeizaCourt: nove sabati mattina gratuiti per 25 ragazzi dai 18 ai 22 anni."
        if it
        else "Apply to #SeizaCourt: nine free Saturday mornings for 25 young people aged 18-22."
    )
    if it:
        h1 = "Candidati a #SeizaCourt"
        lead = "Nove sabati mattina, gratuito, 25 posti, dai 18 ai 22 anni."
        status = "STATO CANDIDATURE:"
        start = "Inizia"
        closed = "Se le candidature sono chiuse: Le candidature sono chiuse. Lasciaci la tua email e ti scriviamo quando riaprono."
        wait = "Se c'è la lista d'attesa: I 25 posti sono assegnati. Puoi entrare in lista d'attesa."
        consent = 'Ho letto l\'<a href="/privacy/">informativa privacy</a> e acconsento al trattamento dei miei dati per la selezione.'
        send = "Invia candidatura"
        review_h = "Rivedi le tue risposte"
        qs = italian_questions()
        next_l, back_l = "Avanti", "Indietro"
    else:
        h1 = "Apply to #SeizaCourt"
        lead = "Nine Saturday mornings, free, 25 places, ages 18-22."
        status = "APPLICATIONS:"
        start = "Start"
        closed = "If applications are closed: Applications are closed. Leave your email and we'll write when they reopen."
        wait = "If there is a waiting list: The 25 places are taken. You can join the waiting list."
        consent = 'I have read the <a href="/en/privacy/">privacy policy</a> and agree to my data being used for the selection.'
        send = "Send application"
        review_h = "Review your answers"
        qs = english_questions()
        next_l, back_l = "Next", "Back"

    qhtml = []
    for q in qs:
        qhtml.append(
            q.replace(">Avanti<", f">{next_l}<").replace(">Indietro<", f">{back_l}<")
        )
    body = f"""
<section class="apply-shell">
  <div class="wrap">
    <p class="mono">{"CANDIDATURA · #SEIZACOURT" if it else "APPLICATION · #SEIZACOURT"}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <p class="mono">{status} [TO CONFIRM: open / closed / waitlist]</p>
    {confirm(closed)}
    {confirm(wait)}
    <form id="apply-form" data-endpoint="{SHEETS}" data-thanks="{L["thanks_ap"]}" novalidate>
      <div data-start>
        <p class="intro">{"Il questionario richiede circa 5 minuti." if it else "The questionnaire takes about 5 minutes."}</p>
        <button type="button" class="btn primary" data-go="start">{start}</button>
        <noscript><p>{"Attiva JavaScript per compilare il modulo, oppure scrivi a edoardoviero@seiza.it." if it else "Enable JavaScript to fill in the form, or write to edoardoviero@seiza.it."}</p></noscript>
      </div>
      {"".join(qhtml)}
      <div data-review hidden>
        <h2>{review_h}</h2>
        <div data-review-list></div>
        <label class="check"><input type="checkbox" name="consenso"> <span>{consent} *</span></label>
        <p class="form-msg" id="apply-msg" role="status"></p>
        <div class="actions">
          <button type="submit" class="btn primary" data-send>{send}</button>
          <button type="button" class="btn" data-go="back">{back_l}</button>
        </div>
      </div>
      <div data-done hidden>
        <h2>{"Candidatura inviata." if it else "Application sent."}</h2>
        <p data-done-body></p>
        {confirm("[TO CONFIRM: reply timing]")}
      </div>
    </form>
  </div>
</section>
"""
    rel = "candidatura/index.html" if it else "en/apply/index.html"
    write(rel, page(L, L["apply"], "students", title, desc, body, extra_js="/assets/js/apply.js"))


def italian_questions():
    comuni_opts = "".join(f"<option>{c}</option>" for c in COMUNI)
    return [
        q_block("q1", 1, "radio", True, "", "Prima di tutto: puoi esserci a tutte e 9 le date?", "Prima di tutto: puoi esserci a tutte e 9 le date?",
                """<fieldset><legend class="qlabel">Prima di tutto: puoi esserci a tutte e 9 le date?</legend>
                <p class="intro">Il percorso è gratuito e i posti sono pochi. Se sai già che mancherai a due o più mattine, ti chiediamo di lasciare spazio a chi potrà viverlo per intero.</p>
                """ + confirm("[TO CONFIRM: final 2027 dates]. Date indicate nei documenti di progetto: sabato 9 e 23 gennaio, 6 e 20 febbraio, 6 e 20 marzo, 3 e 17 aprile, 15 maggio.") + """
                <div class="opts">
                <label class="opt"><input type="radio" name="q1" value="Sì, confermo la mia presenza a tutti e 9 i sabati"> Sì, confermo la mia presenza a tutti e 9 i sabati</label>
                <label class="opt"><input type="radio" name="q1" value="Sì, ci sarò a tutte le date: non vedo l'ora di iniziare"> Sì, ci sarò a tutte le date: non vedo l'ora di iniziare</label>
                <label class="opt"><input type="radio" name="q1" value="Sì, signor capitano!"> Sì, signor capitano!</label>
                <label class="opt"><input type="radio" name="q1" value="__other"> Altro: <input type="text" name="q1_other" aria-label="Altro"></label>
                </div></fieldset>""", "1"),
        q_block("q2", 2, "short", True, "", "Nome e cognome", "Nome e cognome",
                '<label class="qlabel" for="q2">Nome e cognome</label><input id="q2" name="q2" autocomplete="name">', "2"),
        q_block("q3", 3, "short", True, "", "Email a cui ricevere gli aggiornamenti sulla selezione", "Email a cui ricevere gli aggiornamenti sulla selezione",
                '<label class="qlabel" for="q3">Email a cui ricevere gli aggiornamenti sulla selezione</label><input id="q3" name="q3" type="email" autocomplete="email">', "2").replace('data-type="short"', 'data-type="short" data-input="email"'),
        q_block("q4", 4, "select", True, "", "Età (compiuta entro la fine del 2026)", "Età (compiuta entro la fine del 2026)",
                '<label class="qlabel" for="q4">Età (compiuta entro la fine del 2026)</label><select id="q4" name="q4"><option value="">Scegli</option><option>18</option><option>19</option><option>20</option><option>21</option><option>22</option></select>', "2"),
        q_block("q5", 5, "radio", True, "", "Sesso", "Sesso",
                """<fieldset><legend class="qlabel">Sesso</legend><div class="opts">
                <label class="opt"><input type="radio" name="q5" value="M"> M</label>
                <label class="opt"><input type="radio" name="q5" value="F"> F</label>
                <label class="opt"><input type="radio" name="q5" value="Preferisco non rispondere"> Preferisco non rispondere</label>
                </div></fieldset>""", "2"),
        q_block("q6", 6, "select", True, "", "Comune di residenza", "Comune di residenza",
                f'<label class="qlabel" for="q6">Comune di residenza</label><select id="q6" name="q6"><option value="">Scegli</option>{comuni_opts}</select><div data-other-wrap hidden><input name="q6_other" aria-label="Scrivi il tuo Comune"></div>', "2").replace('data-type="select"', 'data-type="select" data-other="Altro"'),
        q_block("q7", 7, "radio", True, "", "Oggi studi, lavori o altro?", "Oggi studi, lavori o altro?",
                """<fieldset><legend class="qlabel">Oggi studi, lavori o altro?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q7" value="Studio alle superiori"> Studio alle superiori</label>
                <label class="opt"><input type="radio" name="q7" value="Studio all'università"> Studio all'università</label>
                <label class="opt"><input type="radio" name="q7" value="Seguo un corso di formazione o un altro percorso di studio"> Seguo un corso di formazione o un altro percorso di studio</label>
                <label class="opt"><input type="radio" name="q7" value="Lavoro"> Lavoro</label>
                <label class="opt"><input type="radio" name="q7" value="__other"> Altro: <input type="text" name="q7_other" aria-label="Altro"></label>
                </div></fieldset>""", "2"),
        q_block("q8", 8, "short", False, "", "Scuola, università, corso o azienda (se studi, indica anche l'anno)", "Scuola, università, corso o azienda",
                '<label class="qlabel" for="q8">Scuola, università, corso o azienda (se studi, indica anche l\'anno)</label><input id="q8" name="q8">', "2"),
        q_block("q9", 9, "radio", True, "", "Come hai conosciuto il progetto?", "Come hai conosciuto il progetto?",
                """<fieldset><legend class="qlabel">Come hai conosciuto il progetto?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q9" value="Instagram"> Instagram</label>
                <label class="opt"><input type="radio" name="q9" value="Newsletter"> Newsletter</label>
                <label class="opt"><input type="radio" name="q9" value="Sito Seiza"> Sito Seiza</label>
                <label class="opt"><input type="radio" name="q9" value="Amici o famiglia"> Amici o famiglia</label>
                <label class="opt"><input type="radio" name="q9" value="Scuola o università"> Scuola o università</label>
                <label class="opt"><input type="radio" name="q9" value="Lavoro"> Lavoro</label>
                <label class="opt"><input type="radio" name="q9" value="Il mio vicino di casa"> Il mio vicino di casa</label>
                <label class="opt"><input type="radio" name="q9" value="L'alieno incontrato al supermercato"> L'alieno incontrato al supermercato</label>
                <label class="opt"><input type="radio" name="q9" value="__other"> Altro: <input type="text" name="q9_other" aria-label="Altro"></label>
                </div></fieldset>""", "2"),
        q_block("q10", 10, "long", True, "", "Perché vuoi dedicare nove sabati mattina a questo percorso?", "Perché vuoi dedicare nove sabati mattina a questo percorso?",
                '<label class="qlabel" for="q10">Perché vuoi dedicare nove sabati mattina a questo percorso?</label><p class="intro">Raccontaci cosa ti spinge a scegliere un\'esperienza di gruppo su crescita personale e imprenditorialità.</p><textarea id="q10" name="q10"></textarea>', "3"),
        q_block("q11", 11, "radio", True, "", "Quale frase ti rappresenta di più?", "Quale frase ti rappresenta di più?",
                """<fieldset><legend class="qlabel">Quale frase ti rappresenta di più?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q11" value="Non ho ancora un'idea, ma il mondo delle startup mi incuriosisce"> Non ho ancora un'idea, ma il mondo delle startup mi incuriosisce</label>
                <label class="opt"><input type="radio" name="q11" value="Non ho ancora un obiettivo preciso, ma voglio mettermi alla prova"> Non ho ancora un obiettivo preciso, ma voglio mettermi alla prova</label>
                <label class="opt"><input type="radio" name="q11" value="Vorrei avviare un progetto, ma non so da dove partire"> Vorrei avviare un progetto, ma non so da dove partire</label>
                <label class="opt"><input type="radio" name="q11" value="Ho già un'idea e voglio capire come svilupparla"> Ho già un'idea e voglio capire come svilupparla</label>
                <label class="opt"><input type="radio" name="q11" value="Voglio acquisire nuove competenze e conoscere persone con interessi simili"> Voglio acquisire nuove competenze e conoscere persone con interessi simili</label>
                <label class="opt"><input type="radio" name="q11" value="__other"> Altro: <input type="text" name="q11_other" aria-label="Altro"></label>
                </div></fieldset>""", "3"),
        q_block("q12", 12, "radio", False, "", "La tua situazione team", "La tua situazione team",
                """<fieldset><legend class="qlabel">La tua situazione team</legend><div class="opts">
                <label class="opt"><input type="radio" name="q12" value="Per ora sono da solo/a"> Per ora sono da solo/a</label>
                <label class="opt"><input type="radio" name="q12" value="Ho già un team"> Ho già un team</label>
                <label class="opt"><input type="radio" name="q12" value="Ho in mente un team, ma non è ancora formato"> Ho in mente un team, ma non è ancora formato</label>
                </div></fieldset>""", "3"),
        q_block("q13", 13, "scale", True, "", "Quanto sei pronto/a a metterti in gioco?", "Quanto sei pronto/a a metterti in gioco?",
                """<fieldset><legend class="qlabel">Quanto sei pronto/a a metterti in gioco?</legend>
                <p class="intro">Quanto sei disposto/a a lavorare in gruppo, ascoltare con rispetto e mettere in discussione i tuoi preconcetti per imparare insieme agli altri?</p>
                <div class="opts">
                <label class="opt"><input type="radio" name="q13" value="1"> 1 · Per niente</label>
                <label class="opt"><input type="radio" name="q13" value="2"> 2</label>
                <label class="opt"><input type="radio" name="q13" value="3"> 3</label>
                <label class="opt"><input type="radio" name="q13" value="4"> 4</label>
                <label class="opt"><input type="radio" name="q13" value="5"> 5 · Assolutamente sì</label>
                </div></fieldset>""", "3"),
        q_block("q14", 14, "short", True, "", "Un tuo punto di forza", "Un tuo punto di forza",
                '<label class="qlabel" for="q14">Un tuo punto di forza</label><p class="intro">Qualcosa che potresti mettere a disposizione del gruppo. Una parola o una frase.</p><input id="q14" name="q14">', "3"),
        q_block("q15", 15, "long", True, "", "Un aspetto di te su cui vuoi lavorare durante il percorso", "Un aspetto di te su cui vuoi lavorare durante il percorso",
                '<label class="qlabel" for="q15">Un aspetto di te su cui vuoi lavorare durante il percorso</label><textarea id="q15" name="q15"></textarea>', "3"),
        q_block("q16", 16, "short", True, "", "Il tuo numero di telefono", "Il tuo numero di telefono",
                '<label class="qlabel" for="q16">Il tuo numero di telefono</label><p class="intro">Ci serve solo se la comunicazione via email dovesse incepparsi.</p>' + confirm("[TO CONFIRM: reply timing]") + '<input id="q16" name="q16" type="tel" autocomplete="tel">', "3").replace('data-type="short"', 'data-type="short" data-input="tel"'),
        q_block("q17", 17, "stars", False, "", "Com'è stata questa candidatura?", "Com'è stata questa candidatura?",
                """<fieldset><legend class="qlabel">Com'è stata questa candidatura?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q17" value="1"> 1</label>
                <label class="opt"><input type="radio" name="q17" value="2"> 2</label>
                <label class="opt"><input type="radio" name="q17" value="3"> 3</label>
                <label class="opt"><input type="radio" name="q17" value="4"> 4</label>
                <label class="opt"><input type="radio" name="q17" value="5"> 5</label>
                </div></fieldset>""", "4"),
    ]


def english_questions():
    comuni_opts = "".join(f"<option>{c}</option>" for c in COMUNI)
    blocks = italian_questions()
    # Rebuild English versions with same field names and Italian sheet keys for the existing spreadsheet.
    return [
        q_block("q1", 1, "radio", True, "", "First: can you be there on all 9 dates?", "Prima di tutto: puoi esserci a tutte e 9 le date?",
                """<fieldset><legend class="qlabel">First: can you be there on all 9 dates?</legend>
                <p class="intro">The programme is free and places are few. If you already know you will miss two or more mornings, please leave the place to someone who can do all of it.</p>
                """ + confirm("[TO CONFIRM: final 2027 dates]. Dates in the project documents: Saturday 9 and 23 January, 6 and 20 February, 6 and 20 March, 3 and 17 April, 15 May.") + """
                <div class="opts">
                <label class="opt"><input type="radio" name="q1" value="Yes, I confirm I can attend all 9 Saturdays"> Yes, I confirm I can attend all 9 Saturdays</label>
                <label class="opt"><input type="radio" name="q1" value="Yes, I will be there on every date"> Yes, I will be there on every date</label>
                <label class="opt"><input type="radio" name="q1" value="Yes, captain!"> Yes, captain!</label>
                <label class="opt"><input type="radio" name="q1" value="__other"> Other: <input type="text" name="q1_other" aria-label="Other"></label>
                </div></fieldset>""", "1"),
        q_block("q2", 2, "short", True, "", "Full name", "Nome e cognome",
                '<label class="qlabel" for="q2">Full name</label><input id="q2" name="q2" autocomplete="name">', "2"),
        q_block("q3", 3, "short", True, "", "Email for selection updates", "Email a cui ricevere gli aggiornamenti sulla selezione",
                '<label class="qlabel" for="q3">Email for selection updates</label><input id="q3" name="q3" type="email" autocomplete="email">', "2").replace('data-type="short"', 'data-type="short" data-input="email"'),
        q_block("q4", 4, "select", True, "", "Age (reached by the end of 2026)", "Età (compiuta entro la fine del 2026)",
                '<label class="qlabel" for="q4">Age (reached by the end of 2026)</label><select id="q4" name="q4"><option value="">Choose</option><option>18</option><option>19</option><option>20</option><option>21</option><option>22</option></select>', "2"),
        q_block("q5", 5, "radio", True, "", "Sex", "Sesso",
                """<fieldset><legend class="qlabel">Sex</legend><div class="opts">
                <label class="opt"><input type="radio" name="q5" value="M"> M</label>
                <label class="opt"><input type="radio" name="q5" value="F"> F</label>
                <label class="opt"><input type="radio" name="q5" value="Prefer not to say"> Prefer not to say</label>
                </div></fieldset>""", "2"),
        q_block("q6", 6, "select", True, "", "Town of residence", "Comune di residenza",
                f'<label class="qlabel" for="q6">Town of residence</label><select id="q6" name="q6"><option value="">Choose</option>{comuni_opts.replace("Altro","Other")}</select><div data-other-wrap hidden><input name="q6_other" aria-label="Write your town"></div>', "2").replace('data-type="select"', 'data-type="select" data-other="Other"'),
        q_block("q7", 7, "radio", True, "", "Are you studying, working, or something else?", "Oggi studi, lavori o altro?",
                """<fieldset><legend class="qlabel">Are you studying, working, or something else?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q7" value="Secondary school"> Secondary school</label>
                <label class="opt"><input type="radio" name="q7" value="University"> University</label>
                <label class="opt"><input type="radio" name="q7" value="A training course or another study path"> A training course or another study path</label>
                <label class="opt"><input type="radio" name="q7" value="Working"> Working</label>
                <label class="opt"><input type="radio" name="q7" value="__other"> Other: <input type="text" name="q7_other" aria-label="Other"></label>
                </div></fieldset>""", "2"),
        q_block("q8", 8, "short", False, "", "School, university, course or company", "Scuola, università, corso o azienda",
                '<label class="qlabel" for="q8">School, university, course or company (if you study, add the year)</label><input id="q8" name="q8">', "2"),
        q_block("q9", 9, "radio", True, "", "How did you hear about the programme?", "Come hai conosciuto il progetto?",
                """<fieldset><legend class="qlabel">How did you hear about the programme?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q9" value="Instagram"> Instagram</label>
                <label class="opt"><input type="radio" name="q9" value="Newsletter"> Newsletter</label>
                <label class="opt"><input type="radio" name="q9" value="Seiza website"> Seiza website</label>
                <label class="opt"><input type="radio" name="q9" value="Friends or family"> Friends or family</label>
                <label class="opt"><input type="radio" name="q9" value="School or university"> School or university</label>
                <label class="opt"><input type="radio" name="q9" value="Work"> Work</label>
                <label class="opt"><input type="radio" name="q9" value="My neighbour"> My neighbour</label>
                <label class="opt"><input type="radio" name="q9" value="The alien I met at the supermarket"> The alien I met at the supermarket</label>
                <label class="opt"><input type="radio" name="q9" value="__other"> Other: <input type="text" name="q9_other" aria-label="Other"></label>
                </div></fieldset>""", "2"),
        q_block("q10", 10, "long", True, "", "Why do you want to spend nine Saturday mornings on this programme?", "Perché vuoi dedicare nove sabati mattina a questo percorso?",
                '<label class="qlabel" for="q10">Why do you want to spend nine Saturday mornings on this programme?</label><textarea id="q10" name="q10"></textarea>', "3"),
        q_block("q11", 11, "radio", True, "", "Which sentence represents you most?", "Quale frase ti rappresenta di più?",
                """<fieldset><legend class="qlabel">Which sentence represents you most?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q11" value="I do not have an idea yet, but startups interest me"> I do not have an idea yet, but startups interest me</label>
                <label class="opt"><input type="radio" name="q11" value="I do not have a precise goal yet, but I want to test myself"> I do not have a precise goal yet, but I want to test myself</label>
                <label class="opt"><input type="radio" name="q11" value="I would like to start a project, but I do not know where to begin"> I would like to start a project, but I do not know where to begin</label>
                <label class="opt"><input type="radio" name="q11" value="I already have an idea and want to see how to develop it"> I already have an idea and want to see how to develop it</label>
                <label class="opt"><input type="radio" name="q11" value="I want new skills and people with similar interests"> I want new skills and people with similar interests</label>
                <label class="opt"><input type="radio" name="q11" value="__other"> Other: <input type="text" name="q11_other" aria-label="Other"></label>
                </div></fieldset>""", "3"),
        q_block("q12", 12, "radio", False, "", "Your team situation", "La tua situazione team",
                """<fieldset><legend class="qlabel">Your team situation</legend><div class="opts">
                <label class="opt"><input type="radio" name="q12" value="For now I am on my own"> For now I am on my own</label>
                <label class="opt"><input type="radio" name="q12" value="I already have a team"> I already have a team</label>
                <label class="opt"><input type="radio" name="q12" value="I have a team in mind, but it is not formed yet"> I have a team in mind, but it is not formed yet</label>
                </div></fieldset>""", "3"),
        q_block("q13", 13, "scale", True, "", "How ready are you to put yourself to the test?", "Quanto sei pronto/a a metterti in gioco?",
                """<fieldset><legend class="qlabel">How ready are you to put yourself to the test?</legend>
                <div class="opts">
                <label class="opt"><input type="radio" name="q13" value="1"> 1 · Not at all</label>
                <label class="opt"><input type="radio" name="q13" value="2"> 2</label>
                <label class="opt"><input type="radio" name="q13" value="3"> 3</label>
                <label class="opt"><input type="radio" name="q13" value="4"> 4</label>
                <label class="opt"><input type="radio" name="q13" value="5"> 5 · Absolutely yes</label>
                </div></fieldset>""", "3"),
        q_block("q14", 14, "short", True, "", "One of your strengths", "Un tuo punto di forza",
                '<label class="qlabel" for="q14">One of your strengths</label><input id="q14" name="q14">', "3"),
        q_block("q15", 15, "long", True, "", "Something about yourself you want to work on", "Un aspetto di te su cui vuoi lavorare durante il percorso",
                '<label class="qlabel" for="q15">Something about yourself you want to work on during the programme</label><textarea id="q15" name="q15"></textarea>', "3"),
        q_block("q16", 16, "short", True, "", "Your phone number", "Il tuo numero di telefono",
                '<label class="qlabel" for="q16">Your phone number</label><p class="intro">We need it only if email does not get through.</p>' + confirm("[TO CONFIRM: reply timing]") + '<input id="q16" name="q16" type="tel" autocomplete="tel">', "3").replace('data-type="short"', 'data-type="short" data-input="tel"'),
        q_block("q17", 17, "stars", False, "", "How was this application?", "Com'è stata questa candidatura?",
                """<fieldset><legend class="qlabel">How was this application?</legend><div class="opts">
                <label class="opt"><input type="radio" name="q17" value="1"> 1</label>
                <label class="opt"><input type="radio" name="q17" value="2"> 2</label>
                <label class="opt"><input type="radio" name="q17" value="3"> 3</label>
                <label class="opt"><input type="radio" name="q17" value="4"> 4</label>
                <label class="opt"><input type="radio" name="q17" value="5"> 5</label>
                </div></fieldset>""", "4"),
    ]


def legal_pages(L):
    it = L["lang"] == "it"
    # privacy
    if it:
        pages = [
            ("privacy/index.html", L["privacy"], "Informativa privacy | Seiza", "Informativa privacy di Seiza S.r.l. Società Benefit.",
             "PRIVACY", "Informativa privacy",
             confirm("[TO CONFIRM: privacy policy text approved by Stefano Toro, legal co-founder]")
             + legal_review()
             + "<p>Titolare del trattamento: Seiza S.r.l. Società Benefit, [TO CONFIRM: registered office], P.IVA [TO CONFIRM].</p>"
             + "<p>Questa pagina sostituisce l'informativa precedente. Il testo completo GDPR va approvato prima del lancio.</p>"
             + "<h2>Candidature</h2><p>I dati inviati dal modulo di candidatura servono alla selezione di #SeizaCourt.</p>"
             + "<h2>Richieste delle imprese</h2><p>I dati inviati dal modulo aziende servono a ricontattarti.</p>"
             + "<h2>Diritti</h2><p>Puoi chiedere accesso, rettifica, cancellazione, limitazione e portabilità scrivendo a edoardoviero@seiza.it. Puoi proporre reclamo al Garante per la protezione dei dati personali.</p>"),
            ("cookie/index.html", L["cookie"], "Cookie | Seiza", "Cookie policy di Seiza.",
             "COOKIE", "Cookie",
             "<p>Questo sito usa solo cookie tecnici necessari al funzionamento.</p>"
             + confirm("[TO CONFIRM: confirm no analytics or third-party cookies in the build]")
             + legal_review()
             + '<p><button type="button" class="btn" data-cookie-prefs aria-expanded="false" aria-controls="cookie-panel">Gestisci preferenze</button></p>'
             + '<div id="cookie-panel" hidden class="confirm"><p>Non ci sono cookie non tecnici da attivare o disattivare. Il sito non usa cookie di profilazione né strumenti di analisi.</p></div>'),
            ("note-legali/index.html", L["legal"], "Note legali | Seiza", "Note legali di Seiza S.r.l. Società Benefit.",
             "NOTE LEGALI", "Note legali",
             "<ul class=\"ruled\"><li>Seiza S.r.l. Società Benefit</li><li>Startup innovativa</li>"
             "<li>Sede legale: [TO CONFIRM: registered office, Bologna]</li>"
             "<li>P.IVA e C.F.: [TO CONFIRM]</li><li>REA: [TO CONFIRM]</li>"
             "<li>Email: edoardoviero@seiza.it</li><li>PEC: [TO CONFIRM]</li></ul>"
             "<p>Società Benefit: Seiza persegue finalità di beneficio comune indicate nel proprio statuto.</p>"
             + confirm("[TO CONFIRM: benefit purpose wording from the statuto]")
             + legal_review()),
        ]
    else:
        pages = [
            ("en/privacy/index.html", L["privacy"], "Privacy policy | Seiza", "Privacy policy of Seiza S.r.l. Società Benefit.",
             "PRIVACY", "Privacy policy",
             confirm("[TO CONFIRM: privacy policy text approved by Stefano Toro]")
             + legal_review()
             + "<p>Data controller: Seiza S.r.l. Società Benefit, [TO CONFIRM: registered office], VAT [TO CONFIRM].</p>"
             + "<p>This page replaces the previous policy. The full GDPR text must be approved before launch.</p>"
             + "<h2>Applications</h2><p>Data sent through the application form is used for #SeizaCourt selection.</p>"
             + "<h2>Company requests</h2><p>Data sent through the company form is used to contact you.</p>"
             + "<h2>Your rights</h2><p>You can ask for access, correction, deletion, restriction and portability by writing to edoardoviero@seiza.it. You can lodge a complaint with the Italian data protection authority.</p>"),
            ("en/cookies/index.html", L["cookie"], "Cookies | Seiza", "Cookie policy of Seiza.",
             "COOKIES", "Cookies",
             "<p>This site only uses technical cookies needed for it to work.</p>"
             + confirm("[TO CONFIRM: confirm no analytics or third-party cookies in the build]")
             + legal_review()
             + '<p><button type="button" class="btn" data-cookie-prefs aria-expanded="false" aria-controls="cookie-panel">Manage preferences</button></p>'
             + '<div id="cookie-panel" hidden class="confirm"><p>There are no non-technical cookies to switch on or off. The site does not use profiling cookies or analytics tools.</p></div>'),
            ("en/legal/index.html", L["legal"], "Legal notice | Seiza", "Legal notice of Seiza S.r.l. Società Benefit.",
             "LEGAL NOTICE", "Legal notice",
             "<ul class=\"ruled\"><li>Seiza S.r.l. Società Benefit</li><li>Innovative startup</li>"
             "<li>Registered office: [TO CONFIRM]</li>"
             "<li>VAT and tax code: [TO CONFIRM]</li><li>REA: [TO CONFIRM]</li>"
             "<li>Email: edoardoviero@seiza.it</li><li>PEC: [TO CONFIRM]</li></ul>"
             "<p>Società Benefit: Seiza pursues the common-benefit purposes set out in its bylaws.</p>"
             + confirm("[TO CONFIRM: benefit purpose wording]")
             + legal_review()),
        ]
    for rel, path, title, desc, k, h1, content in pages:
        body = f'<section class="section"><div class="wrap legal-body"><p class="mono">{k}</p><h1>{h1}</h1>{content}</div></section>'
        write(rel, page(L, path, "", title, desc, body))


def thanks(L):
    it = L["lang"] == "it"
    if it:
        write("aziende/grazie/index.html", page(L, L["thanks_co"], "companies", "Grazie | Seiza", "Richiesta ricevuta.",
              '<section class="thanks"><div class="wrap"><h1>Grazie.</h1><p class="lead">Abbiamo ricevuto la tua richiesta. Ti rispondiamo a breve.</p><p><a class="text-link" href="/aziende/#livelli">Torna ai livelli</a></p></div></section>', noindex=True))
        write("candidatura/grazie/index.html", page(L, L["thanks_ap"], "students", "Candidatura inviata | Seiza", "Candidatura inviata.",
              '<section class="thanks"><div class="wrap"><h1>Candidatura inviata.</h1><p class="lead">Grazie, la tua candidatura è arrivata. Ti scriviamo via email.</p></div></section>', noindex=True))
    else:
        write("en/companies/thanks/index.html", page(L, L["thanks_co"], "companies", "Thank you | Seiza", "Request received.",
              '<section class="thanks"><div class="wrap"><h1>Thank you.</h1><p class="lead">We have your request and will reply soon.</p><p><a class="text-link" href="/en/companies/#livelli">Back to the plans</a></p></div></section>', noindex=True))
        write("en/apply/thanks/index.html", page(L, L["thanks_ap"], "students", "Application sent | Seiza", "Application sent.",
              '<section class="thanks"><div class="wrap"><h1>Application sent.</h1><p class="lead">Thank you, we have your application. We\'ll write to you by email.</p></div></section>', noindex=True))


def extras():
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://seiza.it/sitemap.xml\n", encoding="utf-8")
    urls = [
        "/", "/aziende/", "/ragazzi/", "/ragazzi/seizacourt/", "/candidatura/", "/privacy/", "/cookie/", "/note-legali/",
        "/en/", "/en/companies/", "/en/students/", "/en/students/seizacourt/", "/en/apply/", "/en/privacy/", "/en/cookies/", "/en/legal/",
    ]
    items = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0B0C0F"/><circle cx="32" cy="38" r="18" fill="none" stroke="#FFFFFF" stroke-width="1.5"/><circle cx="32" cy="38" r="10" fill="none" stroke="#FFFFFF" stroke-width="1"/><circle cx="44" cy="22" r="1.4" fill="#FFFFFF"/></svg>\n',
        encoding="utf-8",
    )
    (ROOT / "vercel.json").write_text(
        """{
  "cleanUrls": true,
  "trailingSlash": true,
  "redirects": [
    { "source": "/imprese", "destination": "/aziende/", "permanent": true },
    { "source": "/imprese/", "destination": "/aziende/", "permanent": true },
    { "source": "/seizacourt", "destination": "/ragazzi/seizacourt/", "permanent": true },
    { "source": "/seizacourt/", "destination": "/ragazzi/seizacourt/", "permanent": true }
  ],
  "headers": [
    { "source": "/(.*)", "headers": [
      { "key": "X-Content-Type-Options", "value": "nosniff" },
      { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" }
    ] }
  ]
}
""",
        encoding="utf-8",
    )


def main():
    for L in (IT, EN):
        landing(L)
        companies(L)
        students(L)
        court(L)
        apply_page(L)
        legal_pages(L)
        thanks(L)
    extras()


if __name__ == "__main__":
    main()
