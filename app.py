import streamlit as st
import json, datetime, random, textwrap

st.set_page_config(page_title="Florentine Research Italian", page_icon="📚", layout="wide")

# ----------------------- Data -----------------------
TRACKS = {
    "Archive (ASF & ecclesiastical)": {
        "goals": [
            "Formulare richieste formali: consultazione, riproduzioni, prenotazioni.",
            "Usare correttamente segnatura, filza, busta, c., ff., registro, serie, fondo.",
            "Riassumere e schedare brevi estratti (regesti, inventari, ricordanze)."
        ],
        "glossary": [
            ("segnatura", "call number/identifier for an archival unit"),
            ("fondo / serie", "collection / series"),
            ("filza / busta", "bundle / box"),
            ("c. / ff.", "carta (folio) / folios"),
            ("regesto", "summary/abstract of a document"),
            ("rogito", "notarial act"),
            ("Notarile Antecosimiano", "pre-Cosimo notarial series"),
            ("Mediceo del Principato", "Medici grand ducal series"),
        ],
        "dialogues": [
            ("Al banco dell’Archivio",
             """Ricercatore: Buongiorno, vorrei consultare la filza Mediceo del Principato, segnatura MP 324, ff. 17r–21v.
Impiegata: Ha già compilato il modulo di richiesta?
Ricercatore: Sì, eccolo. È inoltre possibile richiedere una riproduzione digitale dei ff. 18r–19v?
Impiegata: Certamente. Indichi la finalità della riproduzione e accetti le condizioni d’uso.
Ricercatore: Uso accademico, per un articolo in revisione. Grazie mille."""
            )
        ],
        "mini_lessons": [
            ("Citare una segnatura",
             "Formato tipico: Fondo, Serie (se rilevante), Segnatura, unità, carte/folio.\nEsempio: ASF, Mediceo del Principato, Filza 324, ff. 17r–21v."),
            ("Fare una richiesta di riproduzione",
             "Frasi utili: «È possibile ottenere una riproduzione digitale di…»; «Uso: ricerca accademica»; «Accetto i termini d’uso».")
        ],
        "quiz": [
            {
                "q": "Scrivi come citeresti una carta singola della Filza 12 del fondo Notarile Antecosimiano, carta 45r.",
                "hint": "Indica fondo, filza, carta con r/v.",
                "a": ["ASF, Notarile Antecosimiano, Filza 12, c. 45r."]
            }
        ]
    },
    "Library (BNCF/Marucelliana)": {
        "goals": [
            "Ricercare OPAC, richiedere materiali rari, compilare moduli di consultazione.",
            "Gestire prenotazioni, permessi per riproduzioni e limitazioni di consultazione.",
            "Scrivere e-mail formali a biblioteche."
        ],
        "glossary": [
            ("collocazione", "shelfmark/call number"),
            ("scheda catalografica", "catalog record"),
            ("consultazione", "on-site consultation"),
            ("deperibile / raro", "fragile / rare"),
        ],
        "dialogues": [
            ("Alla Biblioteca Nazionale",
             """Ricercatrice: Buongiorno, desidero consultare il manoscritto con collocazione Magl. Cl. VIII 123.
Bibliotecario: Compili questo modulo e lasci un documento d’identità.
Ricercatrice: Grazie. È consentita la riproduzione per uso di studio?
Bibliotecario: Solo senza flash e previa autorizzazione del responsabile di sala.""")
        ],
        "mini_lessons": [
            ("Richiesta formale via email",
             "Oggetto: Richiesta di consultazione — Collocazione [___]\nFormule: «Gentili colleghi», «Chiedo cortesemente…», «Resto a disposizione».")
        ],
        "quiz": [
            {"q": "Come chiedi in modo formale se è possibile prenotare un volume raro per domani mattina?",
             "hint": "Usa condizionale di cortesia.",
             "a": ["Potrei cortesemente prenotare il volume raro per domani mattina?"]}
        ]
    },
    "Museum-Rights (Uffizi, OPD, Photo Permissions)": {
        "goals": [
            "Scrivere richieste per diritti d’immagine e autorizzazioni alla pubblicazione.",
            "Indicare finalità, tiratura, supporto, licenze.",
            "Gestire preventivi e tempistiche."
        ],
        "glossary": [
            ("diritti di immagine", "image rights"),
            ("canone / tariffario", "fee schedule"),
            ("tiratura", "print run"),
            ("diffusione digitale", "digital distribution"),
            ("crediti obbligatori", "mandatory credits/captions")
        ],
        "dialogues": [
            ("Richiesta diritti",
             """Ricercatore: Gentili signori, desidero richiedere l’autorizzazione a pubblicare una fotografia dell’opera [titolo], inv. [n.], per un saggio accademico (tiratura 500 copie, open access post-print).
Ufficio: La preghiamo di compilare il modulo indicando formato, crediti e canone previsto.
Ricercatore: Allego il modulo e accetto le condizioni di utilizzo e i crediti obbligatori.""")
        ],
        "mini_lessons": [
            ("Struttura della richiesta",
             "Indica: opera, inventario, finalità, tiratura, canali, lingua dei crediti, scadenza desiderata.")
        ],
        "quiz": [
            {"q": "Quali tre elementi non possono mancare in una richiesta di diritti d’immagine?",
             "hint": "Opera, uso, condizioni economiche...",
             "a": ["Dati dell’opera (titolo/inventario), finalità d’uso (tiratura/canali), crediti e canone/condizioni."]}
        ]
    },
    "Art-Technique (Vasari/Mannerism)": {
        "goals": [
            "Comprendere terminologia tecnica cinquecentesca.",
            "Riassumere brani e collegarli alle tecniche (cartone, sinopia, doratura).",
            "Distinguere registro storico vs. italiano contemporaneo."
        ],
        "glossary": [
            ("bottega", "workshop"),
            ("cartone", "full-scale drawing"),
            ("sinopia", "underdrawing on arriccio"),
            ("tempera grassa", "egg-oil emulsion paint"),
            ("a fresco / a secco", "on wet plaster / on dry"),
            ("cangiante", "Mannerist color modulation"),
            ("paragone", "debate of arts")
        ],
        "mini_lessons": [
            ("Micro-reading (Vasari, PD)",
             "Esempio breve:\\n«Con mirabile prontezza condusse il cartone e poscia a fresco lavorò la storia…»\\nCompito: estrai 3 termini tecnici e definiscili."),
        ],
        "quiz": [
            {"q": "Definisci in una riga ‘cangiante’.",
             "hint": "Pensare a modulazione cromatica in Mannerismo.",
             "a": ["Tecnica manierista che varia il colore per rendere luci/ombre cambiando tinta, non solo il valore."]}
        ]
    },
    "Paleography & Notarial": {
        "goals": [
            "Lessico dei rogiti, formule d’apertura/chiusura, abbreviazioni tipiche.",
            "Riconoscere date, somme, misure (scudi, lire; braccio fiorentino).",
            "Estrarre metadati per note e appendici."
        ],
        "glossary": [
            ("anno Domini / indizione", "dating formulas"),
            ("testatore / stipulante", "testator / contracting party"),
            ("sottoscritto / instrumentum", "signed / instrument"),
            ("scudi / lire / soldi / denari", "Florentine currency hierarchy"),
            ("braccio fiorentino", "local unit of length")
        ],
        "mini_lessons": [
            ("Abbreviazioni comuni",
             "Es.: q(ue)sta, d(ett)o, p(er), sig(illum), ecc. Strategia: costruisci un glossario personale per mano/scrivente."),
        ],
        "quiz": [
            {"q": "In una trascrizione trovi «ff. 23v–24r». Che significa?",
             "hint": "Fogli e verso/recto.",
             "a": ["Fogli 23 verso fino a 24 recto."]}
        ]
    }
}

FLASHCARDS = {
    "segnatura": "Identificativo archivistico di un’unità (es. ASF, MP 324).",
    "filza": "Unità archivistica fascicolata (bundle).",
    "regesto": "Riassunto strutturato di un documento.",
    "cartone": "Disegno a grandezza naturale per il trasferimento.",
    "sinopia": "Disegno preparatorio su arriccio per affreschi.",
    "cangiante": "Modulazione cromatica tipica del Manierismo.",
    "diritti di immagine": "Autorizzazioni e condizioni per pubblicare immagini.",
    "tiratura": "Numero di copie stampate.",
    "rogito": "Atto notarile.",
    "braccio fiorentino": "Unità di misura storica locale."
}

EMAIL_TEMPLATES = {
    "archivio_riproduzioni": """Oggetto: Richiesta di riproduzione digitale — [Fondo/Segnatura]
Gentili [Ufficio Riproduzioni],
sono [Nome, Affiliazione]. Chiedo cortesemente la riproduzione digitale dei seguenti pezzi:
- Fondo/Serie: [____]
- Segnatura: [____], [c./ff. ____]
Finalità: ricerca accademica (articolo/libro, open access [sì/no]).
Accetto le condizioni d’uso e i crediti indicati. Resto a disposizione per ulteriori informazioni.
Cordiali saluti,
[Firma]
""",
    "diritti_immagine": """Oggetto: Richiesta autorizzazione per diritti d’immagine — [Opera, inv. ____]
Spett.le [Ente],
sono [Nome, Affiliazione]. Desidero richiedere l’autorizzazione a pubblicare l’immagine di:
- Opera: [Titolo], inv. [n.], autore [____], data [____]
Uso: saggio monografico/articolo accademico; tiratura [___], diffusione digitale [sì/no]
Crediti e diciture: seguirò quelli prescritti dall’Ente.
Resto in attesa di un preventivo e delle modalità di pagamento.
Distinti saluti,
[Firma]
""",
    "biblioteca_consultazione": """Oggetto: Prenotazione/consultazione — Collocazione [____]
Gentili colleghi,
chiedo cortesemente di poter consultare il materiale con collocazione [____] il giorno [____].
Se necessario, sono disponibile a firmare le condizioni di consultazione e le norme per le riproduzioni.
Grazie per l’attenzione.
Cordiali saluti,
[Firma]
"""
}

# ----------------------- UI -----------------------
st.title("📚 Florentine Research Italian")
st.caption("Italian for art history researchers working on 16th‑century Florence")

tabs = st.tabs(["Tracks", "Dialogues", "Flashcards", "Quizzes", "Email Templates", "Daily Practice"])

with tabs[0]:
    st.subheader("Tracks & Micro-lessons")
    track = st.selectbox("Choose a track", list(TRACKS.keys()))
    t = TRACKS[track]
    st.markdown("**Goals**")
    for g in t["goals"]:
        st.markdown(f"- {g}")
    st.markdown("**Glossary**")
    for term, defn in t["glossary"]:
        st.markdown(f"- **{term}** — {defn}")
    st.markdown("**Mini-lessons**")
    for title, body in t["mini_lessons"]:
        with st.expander(title):
            st.write(body)

with tabs[1]:
    st.subheader("Role-play Dialogues")
    for tk, data in TRACKS.items():
        if data.get("dialogues"):
            st.markdown(f"### {tk}")
            for title, body in data["dialogues"]:
                with st.expander(title):
                    st.write(body)

with tabs[2]:
    st.subheader("Flashcards (Leitner-style practice)")
    # Simple random practice; full Leitner would need persistence (add later with st.session_state)
    term = st.selectbox("Choose a term", list(FLASHCARDS.keys()))
    if st.button("Show definition"):
        st.info(FLASHCARDS[term])
    if st.button("Practice 5 random terms"):
        import random
        picks = random.sample(list(FLASHCARDS.keys()), k=min(5, len(FLASHCARDS)))
        for p in picks:
            st.markdown(f"**{p}** — {FLASHCARDS[p]}")

with tabs[3]:
    st.subheader("Quick Quizzes")
    tk = st.selectbox("Track", list(TRACKS.keys()), key="quiz_track")
    data = TRACKS[tk]
    if data.get("quiz"):
        for i, q in enumerate(data["quiz"], 1):
            st.markdown(f"**Q{i}.** {q['q']}")
            st.caption(f"Hint: {q.get('hint','—')}")
            ans = st.text_area("Your answer", key=f"ans_{tk}_{i}")
            if st.button(f"Show sample answer {i}"):
                for a in q["a"]:
                    st.success(a)
    else:
        st.info("No quiz items for this track yet.")

with tabs[4]:
    st.subheader("Email/Form Templates")
    k = st.selectbox("Template", list(EMAIL_TEMPLATES.keys()))
    st.code(EMAIL_TEMPLATES[k])

with tabs[5]:
    st.subheader("Daily Practice (≈10 minutes)")
    import random
    tk = random.choice(list(TRACKS.keys()))
    lesson = random.choice(TRACKS[tk]["mini_lessons"])
    st.markdown(f"**Micro-lesson — {tk}: {lesson[0]}**")
    st.write(lesson[1])
    if TRACKS[tk].get("dialogues"):
        title, body = random.choice(TRACKS[tk]["dialogues"])
        st.markdown(f"**Dialogue — {title}**")
        st.write(body)
    terms = random.sample(list(FLASHCARDS.keys()), k=min(3,len(FLASHCARDS)))
    st.markdown("**Flashcards**")
    for t in terms:
        st.markdown(f"- **{t}** — {FLASHCARDS[t]}")
    task = random.choice([
        "Scrivi un’email per richiedere la riproduzione di ff. 18r–19v (uso accademico).",
        "Cita correttamente una segnatura (a tua scelta).",
        "Definisci ‘cartone’ e spiega il suo uso in una bottega del Cinquecento.",
        "Spiega in due righe cosa s’intende per ‘cangiante’ con un esempio."
    ])
    st.markdown(f"**Task now:** {task}")
