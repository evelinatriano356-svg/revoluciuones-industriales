import streamlit as st

st.set_page_config(
    page_title="Revoluciones Industriales y Planeta",
    page_icon="🌎",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main {background: linear-gradient(180deg, #f5fbff 0%, #ffffff 42%);}
    .hero {
        padding: 2rem 2.2rem; border-radius: 22px;
        background: linear-gradient(120deg, #123b5d, #167d8d);
        color: white; margin-bottom: 1rem;
    }
    .hero h1 {color: white; font-size: 2.35rem; margin-bottom: .35rem;}
    .hero p {color: #e8f7fb; font-size: 1.08rem;}
    .small-note {color: #526477; font-size: .92rem;}
    div[data-testid="stMetric"] {
        background: #eef7f8; border: 1px solid #d5e9e9;
        padding: 12px; border-radius: 14px;
    }
    .axis-card {
        background: #f4f8fb; border-left: 5px solid #16818a;
        padding: 12px 16px; border-radius: 8px; margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🌎 Proyecto final")
st.sidebar.caption("Historia industrial e impacto ambiental")
st.sidebar.info("Explora las siete secciones desde las pestañas de la parte superior.")
st.sidebar.markdown("---")
st.sidebar.markdown("**Tema:** Las revoluciones industriales y sus efectos en el planeta.")
st.sidebar.caption("Contenido organizado a partir de la guía del proyecto final.")

st.markdown("""
<div class="hero">
  <h1>🌎 Revoluciones industriales y nuestro planeta</h1>
  <p>Un recorrido por cuatro grandes cambios tecnológicos y sus consecuencias en los sistemas naturales.</p>
</div>
""", unsafe_allow_html=True)

tabs = st.tabs([
    "🏠 Inicio", "🕰️ Línea del tiempo", "⚙️ 1ª Revolución",
    "🚂 2ª Revolución", "💻 3ª Revolución", "🤖 4ª Revolución",
    "🌱 Propuesta de valor"
])

revoluciones = [
    {
        "nombre": "Primera Revolución Industrial",
        "periodo": "1760–1870",
        "simbolo": "🚂 Máquina de vapor",
        "invento": "Máquina de vapor",
        "anio": "1769 (patente de James Watt)",
        "energia": "Carbón mineral y vapor de agua.",
        "materiales": "Hierro, carbón, madera y algodón.",
        "resumen": "La producción comenzó a mecanizarse. Las fábricas textiles y el transporte ferroviario crecieron gracias a la máquina de vapor.",
        "ejes": [
            ("Atmósfera", "Humo, hollín y dióxido de azufre (SO₂); primeras emisiones masivas de dióxido de carbono (CO₂)."),
            ("Hidrósfera", "Ríos teñidos por tintes textiles y agua consumida por las calderas."),
            ("Litósfera", "Minería de carbón y hierro, escombreras y erosión asociada a la tala."),
            ("Biósfera", "Pérdida de hábitat por tala masiva y expansión urbana."),
            ("Cadena trófica", "La tala destruye el eslabón de productores; la caza y la pesca pasan a escala comercial.")
        ]
    },
    {
        "nombre": "Segunda Revolución Industrial",
        "periodo": "1870–1914",
        "simbolo": "💡 Bombilla eléctrica",
        "invento": "Bombilla eléctrica / alumbrado eléctrico",
        "anio": "Década de 1870",
        "energia": "Electricidad y derivados del petróleo; también carbón.",
        "materiales": "Acero, cobre, hierro y petróleo.",
        "resumen": "La electricidad, el acero, el petróleo y la producción en serie transformaron las fábricas, las ciudades y el transporte.",
        "ejes": [
            ("Atmósfera", "Smog fotoquímico; SO₂ y óxidos de nitrógeno (NOx) que contribuyen a la lluvia ácida; plomo procedente de la gasolina."),
            ("Hidrósfera", "Derrames de petróleo, aguas negras sin tratar y mercurio industrial."),
            ("Litósfera", "Minería de carbón, hierro y cobre; suelos contaminados con metales pesados."),
            ("Biósfera", "Bosques dañados por lluvia ácida y ríos con menos peces."),
            ("Cadena trófica", "La lluvia ácida daña la vegetación acuática y afecta la base de la cadena; aumenta la sobrepesca.")
        ]
    },
    {
        "nombre": "Tercera Revolución Industrial",
        "periodo": "1945–2000",
        "simbolo": "💻 Computadora",
        "invento": "Computadora y microprocesador",
        "anio": "1946 (computadora electrónica ENIAC); 1971 (microprocesador comercial)",
        "energia": "Electricidad, petróleo, gas y energía nuclear.",
        "materiales": "Silicio, cobre, plásticos y materiales para componentes electrónicos.",
        "resumen": "La electrónica, la informática, las telecomunicaciones y la automatización cambiaron la producción y la comunicación.",
        "ejes": [
            ("Atmósfera", "Los CFC contribuyeron al deterioro de la capa de ozono; aumentaron las emisiones de CO₂."),
            ("Hidrósfera", "Microplásticos, contaminación térmica y contaminación radiactiva asociada al accidente de Chernóbil (1986)."),
            ("Litósfera", "Residuos radiactivos de larga vida y acumulación de residuos electrónicos."),
            ("Biósfera", "Extinción acelerada; el DDT adelgaza las cáscaras de huevo de algunas aves; zonas muertas por fertilizantes."),
            ("Cadena trófica", "Bioacumulación y biomagnificación: algunas sustancias tóxicas se concentran al subir de nivel; eutrofización y sobrepesca industrial.")
        ]
    },
    {
        "nombre": "Cuarta Revolución Industrial",
        "periodo": "2001–actualidad",
        "simbolo": "🤖 Inteligencia artificial y robot",
        "invento": "Sistemas inteligentes, robótica e Internet de las cosas",
        "anio": "Siglo XXI; expansión de Industria 4.0 desde la década de 2010",
        "energia": "Electricidad para centros de datos, redes y dispositivos; su impacto depende de cómo se genera.",
        "materiales": "Litio, cobalto, tierras raras, silicio, cobre y otros materiales electrónicos.",
        "resumen": "La inteligencia artificial, los datos, la conectividad, la robótica y los sistemas automatizados integran el mundo físico y digital.",
        "ejes": [
            ("Atmósfera", "Consumo eléctrico de centros de datos y emisiones de gases asociadas a la generación de energía y al reciclaje informal."),
            ("Hidrósfera", "Agua utilizada para enfriar centros de datos y evaporación de salares relacionada con ciertas actividades de extracción de litio."),
            ("Litósfera", "Minería de litio, cobalto y tierras raras; residuos electrónicos y rellenos sanitarios."),
            ("Biósfera", "Riesgo de pérdida de hábitat y disminución de polinizadores; también hay monitoreo satelital y con IA para apoyar la conservación."),
            ("Cadena trófica", "La pérdida de polinizadores afecta la reproducción de plantas; los microplásticos pueden llegar a distintos niveles de la cadena.")
        ]
    }
]

with tabs[0]:
    st.subheader("Bienvenido/a")
    st.write(
        "Esta aplicación explica cómo las cuatro revoluciones industriales cambiaron la vida "
        "de las personas y cómo sus tecnologías y formas de producción se relacionan con el ambiente."
    )
    c1, c2, c3 = st.columns(3)
    c1.metric("Revoluciones", "4")
    c2.metric("Ejes ambientales", "5")
    c3.metric("Secciones", "7")
    st.markdown("### ¿Para qué sirve?")
    st.write("Para conocer los inventos que marcaron cada etapa industrial, comparar sus fuentes de energía y materiales, e identificar consecuencias ambientales.")
    st.markdown("### ¿Cómo se usa?")
    st.write("Selecciona cualquiera de las siete pestañas de arriba. En la línea del tiempo encontrarás el orden histórico; en cada revolución podrás consultar su ficha y los cinco ejes ambientales; al final encontrarás propuestas de acción.")
    st.info("Idea principal: el desarrollo tecnológico puede mejorar la vida, pero necesita decisiones responsables para reducir sus impactos ambientales.")

with tabs[1]:
    st.subheader("Las cuatro revoluciones en orden")
    st.caption("Fechas y símbolos principales para ubicar cada transformación.")
    for i, r in enumerate(revoluciones, 1):
        st.markdown(f"### {i}. {r['nombre']} · {r['periodo']}")
        st.write(f"**Invento símbolo:** {r['simbolo']}")
        st.write(r["resumen"])
        if i != 4:
            st.markdown("---")
    st.caption("Las fechas son periodizaciones históricas aproximadas; los cambios tecnológicos ocurrieron gradualmente y no al mismo tiempo en todos los países.")

for tab, r in zip(tabs[2:6], revoluciones):
    with tab:
        st.subheader(r["nombre"])
        st.markdown(f"**Periodo:** {r['periodo']}")
        st.write(r["resumen"])
        a, b = st.columns(2)
        with a:
            st.markdown("### 🧩 Ficha tecnológica")
            st.write(f"**Invento símbolo:** {r['invento']}")
            st.write(f"**Año o referencia:** {r['anio']}")
            st.write(f"**Energía:** {r['energia']}")
            st.write(f"**Materiales:** {r['materiales']}")
        with b:
            st.markdown("### 🔎 Idea clave")
            st.write("Cada avance tecnológico depende de recursos naturales y puede generar beneficios y costos ambientales.")
            st.write("Observar los cinco ejes permite entender que aire, agua, suelo, seres vivos y alimentación están conectados.")
        st.markdown("---")
        st.markdown("### 🌿 Los cinco ejes ambientales")
        for eje, descripcion in r["ejes"]:
            st.markdown(f'<div class="axis-card"><strong>{eje}</strong><br>{descripcion}</div>', unsafe_allow_html=True)

with tabs[6]:
    st.subheader("Propuesta de valor: tecnología con responsabilidad")
    st.write(
        "La actividad humana transforma el planeta. La industria y la tecnología han permitido "
        "producir alimentos, comunicarnos, transportarnos y atender necesidades; sin embargo, "
        "también pueden aumentar la contaminación, el consumo de agua y energía, la extracción "
        "de minerales y la pérdida de biodiversidad."
    )
    st.write(
        "Podemos disminuir el impacto negativo y potenciar el positivo si elegimos tecnologías "
        "más limpias, alargamos la vida útil de los productos, protegemos los ecosistemas y "
        "tomamos decisiones basadas en información."
    )
    st.markdown("### Tres acciones concretas y comprobables")
    acciones = [
        ("1. Separar y entregar correctamente los residuos electrónicos",
         "En casa o en la escuela, reunir pilas, cables y aparatos en un punto de acopio autorizado. "
         "Comprobar la acción con el registro de entregas o una fotografía del comprobante."),
        ("2. Reducir el consumo de electricidad",
         "Apagar luces y equipos cuando no se utilicen y activar el ahorro de energía. "
         "Comprobarlo comparando el consumo mensual en el recibo de electricidad."),
        ("3. Cuidar el agua y las áreas verdes",
         "Reparar fugas, evitar tirar aceite o sustancias al drenaje y participar en el cuidado de plantas nativas. "
         "Comprobarlo con una bitácora de mantenimiento, jornadas y seguimiento de las plantas.")
    ]
    for titulo, detalle in acciones:
        st.markdown(f"**{titulo}**")
        st.write(detalle)
    st.markdown("### El nosotros")
    st.write(
        "Nosotros, como estudiantes, familias y comunidad, podemos impulsar estos cambios con "
        "hábitos diarios, acuerdos colectivos y participación. La responsabilidad no depende de "
        "una sola persona: escuelas, empresas, gobiernos y ciudadanía deben colaborar para que "
        "la innovación tecnológica también cuide la vida."
    )
    st.success("Nuestro compromiso: aprovechar la tecnología sin olvidar que dependemos de la naturaleza.")

st.markdown("---")
st.caption("Proyecto escolar · Revoluciones industriales y sus impactos ambientales")
