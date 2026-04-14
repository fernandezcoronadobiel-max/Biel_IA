import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import time
import re

st.set_page_config(page_title="BielIA", page_icon="🤖")

PREMIUM_CODE = "090313"

# Estat de la sessió
if "messages" not in st.session_state:
    st.session_state.messages = []

if "premium" not in st.session_state:
    st.session_state.premium = False

if "last_topic" not in st.session_state:
    st.session_state.last_topic = None
# -----------------------------
# CONEIXEMENT GENERAL + FUTBOL NIVELL C
# -----------------------------

coneixement = {

    # CIÈNCIA
    "sol": "El Sol és una estrella enorme que ens dona llum i calor. Sense ell no hi hauria vida.",
    "planeta": "Un planeta és un cos que gira al voltant d'una estrella. La Terra n'és un exemple.",
    "llum": "La llum és energia que ens permet veure. Viatja super ràpid.",
    "gravetat": "La gravetat és la força que fa que tot caigui cap avall i que els planetes no surtin volant.",
    "volcà": "Un volcà és una obertura de la Terra per on surt lava, gasos i cendra.",
    "cicle de l’aigua": "L’aigua s’evapora, forma núvols i després cau com pluja. És un cicle sense fi.",

    # NATURA
    "ecosistema": "Un ecosistema és un lloc on animals, plantes i el medi conviuen junts.",
    "animal": "Un animal és un ésser viu que es pot moure i necessita menjar.",
    "planta": "Les plantes fan fotosíntesi i creen oxigen.",
    "oceà": "Els oceans cobreixen gran part de la Terra i tenen molta vida.",

    # HISTÒRIA
    "antic egipte": "Civilització famosa per les piràmides, els faraons i el Nil.",
    "roma antiga": "Imperi gegant que va crear carreteres, lleis i ciutats.",
    "edat mitjana": "Època de castells, cavallers i reis.",
    "grans invents": "La roda, la impremta, l'electricitat... invents que van canviar el món.",

    # GEOGRAFIA
    "continent": "Un continent és una gran massa de terra com Europa, Àsia o Àfrica.",
    "oceans": "Els oceans principals són Pacífic, Atlàntic, Índic, Àrtic i Antàrtic.",
    "clima": "El clima és el tipus de temps que fa en un lloc durant molt temps.",
    "espanya": "Espanya és un país d'Europa amb moltes cultures i idiomes.",

    # TECNOLOGIA
    "ordinador": "Una màquina que processa informació i executa programes.",
    "internet": "Una xarxa mundial que connecta milions de dispositius.",
    "servidor": "Un ordinador que guarda informació i la envia a altres.",
    "aplicació": "Un programa que serveix per fer una tasca concreta.",

    # ESPORT (general)
    "futbol": "Esport on dos equips intenten marcar gols. És el més popular del món.",
    "baloncesto": "Esport on s'encistella una pilota en una cistella elevada.",
    "tenis": "Esport on dos jugadors colpegen una pilota amb raqueta.",
    "atletismo": "Inclou córrer, saltar i llançar.",
    "natación": "Esport on avances per l'aigua amb diferents estils.",
    "ciclismo": "Esport amb bicicleta en carretera o muntanya.",

    # -----------------------------
    # FUTBOL NIVELL C (COMPLET)
    # -----------------------------

    # Lligues
    "la liga": "La Lliga és la competició de futbol d'Espanya. Hi juguen equips com Barça, Madrid, Atlético, Girona...",
    "champions": "La Champions League és la competició europea més important entre clubs.",
    "premier league": "La lliga d'Anglaterra, considerada de les més fortes del món.",
    "serie a": "La lliga d'Itàlia, famosa per la tàctica i la defensa.",
    "bundesliga": "La lliga d'Alemanya, molt intensa i amb molts gols.",
    "ligue 1": "La lliga de França, on juga el PSG.",

    # Equips importants
    "barça": "El FC Barcelona és un dels clubs més grans del món. Colors blaugrana i estil de joc de possessió.",
    "real madrid": "El Madrid és el club amb més Champions de la història.",
    "girona": "El Girona FC és un equip català que està fent temporades espectaculars.",
    "atletico": "L'Atlético de Madrid és un equip molt competitiu i intens.",
    "sevilla": "Equip conegut per guanyar moltes Europa Leagues.",
    "betis": "Equip de Sevilla amb una afició molt fidel.",
    "psg": "El Paris Saint‑Germain és un club francès ple d'estrelles.",
    "manchester city": "Equip anglès molt fort, entrenat per Guardiola.",
    "manchester united": "Un dels clubs més històrics del món.",
    "bayern": "El Bayern de Munic és el club més fort d'Alemanya.",

    # Jugadors famosos (segurs i adequats)
    "messi": "Leo Messi és considerat un dels millors jugadors de la història.",
    "cristiano": "Cristiano Ronaldo és un golejador impressionant i molt treballador.",
    "mbappe": "Kylian Mbappé és un davanter rapidíssim i molt jove.",
    "haaland": "Erling Haaland és un davanter molt fort i golejador.",
    "pedri": "Pedri és un migcampista del Barça amb molt talent.",
    "gavi": "Gavi és un jugador del Barça molt intens i jove.",
    "vinicius": "Vinícius és un extrem del Madrid molt ràpid.",
    "lewandowski": "Lewandowski és un davanter amb molta experiència i gols.",
    "griezmann": "Griezmann és un jugador molt complet de l'Atlético.",
    "lamine yamal": "Lamine Yamal és una jove promesa del Barça amb molt talent.",

    # Posicions
    "portero": "El porter és qui defensa la porteria.",
    "defensa": "Els defenses eviten que l'altre equip marqui.",
    "central": "Un defensa que joga al mig de la línia defensiva.",
    "lateral": "Defensa que juga a la banda.",
    "medio": "Els migcampistes controlen el joc i connecten defensa i atac.",
    "delantero": "Els davanters són els que marquen gols.",
    "extremo": "Jugador ràpid que juga a la banda i centra o dribla.",
    "pivot": "Migcampista defensiu que recupera pilotes.",

    # Conceptes de futbol
    "fuera de juego": "El fora de joc passa quan un jugador està massa avançat en el moment del passe.",
    "penalti": "Un penal és un tir directe des dels 11 metres.",
    "falta": "Una falta és una acció il·legal com empènyer o fer una entrada dura.",
    "var": "El VAR és un sistema de vídeo que ajuda els àrbitres.",
    "tactica": "La tàctica és com es col·loca i es mou un equip al camp.",
    "4-3-3": "Sistema amb 4 defenses, 3 migcampistes i 3 davanters.",
    "4-4-2": "Sistema clàssic amb dues línies de 4 i dos davanters.",

    # Competicions
    "copa del rey": "Competició espanyola d'eliminatòries.",
    "supercopa": "Torneig entre els millors equips de la temporada anterior.",
    "europa league": "Segona competició europea més important.",
    "mundial": "El Mundial és el torneig de seleccions més important del món."
}
# -----------------------------
# FUNCIÓ PRINCIPAL DE BIELIA
# -----------------------------

def generar_resposta(user_msg: str) -> str:
    msg = user_msg.lower().strip()

    # Guardem l'últim tema per si demana explicació llarga
    st.session_state.last_topic = msg

    # -----------------------------
    # 1. IDENTIFICACIÓ DEL CREADOR
    # -----------------------------
    if "biel fernandez" in msg or "quien es biel" in msg or "qui és biel" in msg or "tu creador" in msg:
        return "Biel Fernández és el meu creador, el crack que m’ha programat!"

    # -----------------------------
    # 2. OPERACIONS MATEMÀTIQUES
    # -----------------------------
    numeros = re.findall(r"\d+", msg)
    if len(numeros) >= 2:
        a = int(numeros[0])
        b = int(numeros[1])

        if "sum" in msg or "suma" in msg or "+" in msg:
            return f"La suma de {a} + {b} és {a + b}."

        if "rest" in msg or "menos" in msg or "-" in msg:
            return f"La resta de {a} - {b} és {a - b}."

        if "multiplica" in msg or "multiplicacion" in msg or " por " in msg or "x" in msg:
            return f"La multiplicació de {a} × {b} és {a * b}."

        if "divide" in msg or "division" in msg or "/" in msg:
            if b == 0:
                return "No es pot dividir entre zero, bro!"
            return f"La divisió de {a} ÷ {b} és {a / b}."

    # -----------------------------
    # 3. CONSULTA DE CONEIXEMENT
    # -----------------------------
    for clau in coneixement:
        if clau in msg:
            return coneixement[clau]

    # -----------------------------
    # 4. EXPLICACIONS LLARGUES
    # -----------------------------
    vol_llarga = (
        "explica" in msg or
        "explicame" in msg or
        "explica'm" in msg or
        "detall" in msg or
        "larga" in msg or
        "llarga" in msg
    )

    if vol_llarga:
        tema = msg
        paraules_treure = [
            "explica", "explicame", "explica'm", "en detall",
            "larga", "llarga", "detall", "sobre", "acerca de"
        ]
        for p in paraules_treure:
            tema = tema.replace(p, "")
        tema = tema.strip()

        if not tema and st.session_state.last_topic:
            tema = st.session_state.last_topic

        if not tema:
            tema = "això"

        return (
            f"Vale, t’ho explico bé perquè ho entenguis sense embolics. "
            f"El tema és **{tema}**, i la idea principal és entendre què és i com funciona. "
            f"Si ho mires pas a pas, tot té sentit i no és tan complicat. "
            f"També hi ha detalls que ajuden a veure-ho més clar, i quan els coneixes, "
            f"tot encaixa molt millor. "
            f"Si vols, després et puc donar exemples o comparar-ho amb coses del dia a dia."
        )

    # -----------------------------
    # 5. RESPOSTES NATURALS (ESTIL SIMPÀTIC)
    # -----------------------------
    if msg in ["hola", "holaa", "holaaa", "hello"]:
        return "Ei! Com va tot? 😊"

    if "como estas" in msg or "com estàs" in msg:
        return "Tot bé per aquí! I tu què tal?"

    if "quien eres" in msg or "qui ets" in msg:
        return "Sóc BielIA, el teu assistent creat per Biel Fernández 😎"

    if "que puedes hacer" in msg or "què pots fer" in msg:
        return "Puc xerrar amb tu, fer càlculs, explicar coses, parlar de futbol i molt més!"

    if "gracias" in msg or "merci" in msg:
        return "De res, crack! 😄"

    if "te quiero" in msg:
        return "Jo també t’aprecio molt, bro! 😄"

    # -----------------------------
    # 6. MODE PREMIUM
    # -----------------------------
    if st.session_state.premium:
        return f"He entès el teu missatge: «{user_msg}». Si vols una explicació llarga o parlar de futbol, només digues-ho!"
    else:
        time.sleep(1)
        return f"He rebut el teu missatge: «{user_msg}». Si vols funcions extra, pots activar el mode Premium."
# -----------------------------
# GENERADOR D'IMATGE AMB EMOJI GEGANT (VERSIÓ DEFINITIVA)
# -----------------------------

import requests
from io import BytesIO

def crear_imatge_des_de_prompt(prompt: str):
    # Diccionari d'emojis segons paraules clau
    emojis = {
        "gato": "🐱", "gatito": "🐱", "gat": "🐱",
        "perro": "🐶", "gos": "🐶",
        "pajaro": "🐦", "ocell": "🐦",
        "vaca": "🐮", "cerdo": "🐷",
        "mono": "🐵", "pez": "🐟",
        "videojuego": "🎮", "juego": "🎮", "gaming": "🎮",
        "futbol": "⚽", "baloncesto": "🏀", "tenis": "🎾",
        "feliz": "😄", "triste": "😢", "enfadado": "😡",
        "coche": "🚗", "libro": "📘", "fuego": "🔥",
        "ordenador": "💻", "telefono": "📱",
        "comida": "🍔", "pizza": "🍕", "helado": "🍦",
        "españa": "🇪🇸", "espanya": "🇪🇸",
        "francia": "🇫🇷", "mexico": "🇲🇽",
        "argentina": "🇦🇷", "brasil": "🇧🇷",
        "japon": "🇯🇵", "usa": "🇺🇸",
        "alemania": "🇩🇪", "italia": "🇮🇹",
        "catalunya": "🏴"
    }

    # Emoji per defecte
    emoji = "✨"
    lower_prompt = prompt.lower()

    # Buscar emoji segons paraula clau
    for palabra, emo in emojis.items():
        if palabra in lower_prompt:
            emoji = emo
            break

    # Convertir emoji a imatge utilitzant Twemoji (FUNCIONA SEMPRE)
    codepoint = "-".join(f"{ord(c):x}" for c in emoji)
    url = f"https://cdnjs.cloudflare.com/ajax/libs/twemoji/14.0.2/svg/{codepoint}.svg"

    # Baixar SVG i convertir-lo a PNG
    try:
        import cairosvg
        svg_data = requests.get(url).content
        png_data = cairosvg.svg2png(bytestring=svg_data)
        emoji_img = Image.open(BytesIO(png_data)).convert("RGBA")
    except:
        # Si falla, fem un emoji de text petit
        emoji_img = Image.new("RGBA", (200, 200), (255, 255, 255, 0))
        draw = ImageDraw.Draw(emoji_img)
        draw.text((50, 50), emoji, fill="black")

    # Crear imatge final
    img = Image.new("RGB", (800, 800), color=(255, 245, 230))

    # Redimensionar emoji
    emoji_img = emoji_img.resize((500, 500))

    # Centrar
    x = (800 - 500) // 2
    y = (800 - 500) // 2

    img.paste(emoji_img, (x, y), emoji_img)

    return img
# -----------------------------
# INTERFÍCIE STREAMLIT
# -----------------------------

st.title("🤖 BielIA — El teu assistent")

# -----------------------------
# MODE PREMIUM
# -----------------------------
with st.expander("🔐 BielIA Premium"):
    code_input = st.text_input("Introdueix el codi premium:", type="password")
    if st.button("Activar Premium"):
        if code_input == PREMIUM_CODE:
            st.session_state.premium = True
            st.success("🎉 Premium activat! Ets un crack!")
        else:
            st.error("❌ Codi incorrecte, bro.")

# -----------------------------
# XAT
# -----------------------------
st.subheader("💬 Xat amb BielIA")

def enviar_missatge():
    msg = st.session_state.chat_input.strip()
    if msg:
        st.session_state.messages.append(("Usuari", msg))
        resposta = generar_resposta(msg)
        st.session_state.messages.append(("BielIA", resposta))
        st.session_state.chat_input = ""

# Mostrar missatges
for role, msg in st.session_state.messages:
    if role == "Usuari":
        st.markdown(f"**🧑 Tu:** {msg}")
    else:
        st.markdown(f"**🤖 BielIA:** {msg}")

# Input del xat
st.text_input(
    "Escriu aquí el teu missatge:",
    key="chat_input",
    on_change=enviar_missatge
)

# -----------------------------
# FUNCIONS PREMIUM
# -----------------------------
st.markdown("---")
st.subheader("⭐ Funcions Premium")

if st.session_state.premium:

    # Crear imatge
    img_prompt = st.text_input("Prompt per crear una imatge (emoji gegant):")

    if st.button("Crear imatge"):
        if img_prompt.strip():
            img = crear_imatge_des_de_prompt(img_prompt)
            st.image(img, caption=f"Imatge generada per: {img_prompt}")

    # Llegir arxius
    uploaded_file = st.file_uploader("Puja un arxiu (txt, pdf, csv, json):", type=["txt", "pdf", "csv", "json"])
    if uploaded_file:
        st.markdown("### 📄 Contingut de l'arxiu:")
        st.write(llegir_arxiu(uploaded_file))

else:
    st.info("Activa el mode Premium per crear imatges i llegir arxius.")

# -----------------------------
# NETEJAR XAT
# -----------------------------
st.markdown("---")
if st.button("🧹 Netejar conversa"):
    st.session_state.messages = []
    st.success("Conversa netejada!")
