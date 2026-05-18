
import streamlit as st

from streamlit_sortables import sort_items

st.set_page_config(page_title="Misión Uruguay: Quiz y Español", page_icon="uy")
st.title("Misión Uruguay")
st.image("https://lh3.googleusercontent.com/gps-cs-s/APNQkAGXT2H79gwl8GJYPBc0Adho2crci9sUViQB6FNeo3s3F6zeb9c-OaSf2p4Kg6CoQ7P9Q0er820WPb5J7c186JxozJMXNX9p4I79Hgf7SgriLDQ5kc0XfX2F1m4v7_e7n8o0PJJJLg=s680-w680-h510-rw", width=300, caption="Palacio Salvo, Montevideo - Uruguay")
st.write("¡Bienvenido! Aprende sobre geografía, cultura y gramática.")

if 'pontos' not in st.session_state:
    st.session_state.pontos = 0

tab_gerais, tab_turismo, tab_cultura, tab_linguagem, tab_curiosidades, tab_resultado = st.tabs([
    "🌍 Dados Gerais", 
    "📍 Turismo / Lugares", 
    "🎨 Cultura e Tradições", 
    "🗣️ Linguagem e Expressões", 
    "💡 Curiosidades",
    "🏆 Resultado Final"
])

with tab_gerais:
    st.header("Dados Gerais e Geografia")

    st.subheader("1. ¿Cuál es la capital del país?")
    res_geo1 = st.selectbox("Selecciona la ciudad:", ["Seleccione", "Punta del Este", "Montevideo", "Colonia del Sacramento"], key="geo1")
    if res_geo1 == "Montevideo":
        st.success("¡Correcto! Es el centro político y cultural.")
        if f"p1_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p1_concluida = True
    elif res_geo1 != "Seleccione":
        st.error("Incorrecto. Tip: Es una de las ciudades con mejor calidad de vida in Latam.")
    st.divider()

    st.subheader("2. ¿Con qué países tiene frontera Uruguay?")
    res_geo2 = st.radio("Elige una opção:", ["Brasil y Paraguay", "Argentina y Chile", "Brasil y Argentina"], key="geo2")
    if st.button("Verificar resposta", key="btn2"):
        if res_geo2 == "Brasil y Argentina":
            st.success("¡Correcto! Uruguay está entre los dos gigantes del sur.")
            if f"p2_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p2_concluida = True
        else:
            st.error("Incorrecto. ¡Revisa el mapa!")
    st.divider()

    st.subheader("3. ¿Cuál es el punto más alto del país?")
    res_geo3 = st.selectbox("Opciones:", ["Sellecione", "Cerro Catedral", "Monte Everest", "Cerro de Montevideo"], key="geo3")
    if res_geo3 == "Cerro Catedral":
        st.success("Bien! El Cerro Catedral mide 513 metros.")
        if f"p3_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p3_concluida = True
    elif res_geo3 != "Sellecione":
        st.error("Incorrecto. Uruguay es un país de relieve suave.")
    st.divider()

    st.subheader("4. 🖱️ ¡Desafío de Arrastrar! Ordena estos países sudamericanos de MAYOR a MENOR territorio:")
    st.caption("Dica: Arraste os blocos para ordenar e clique em verificar.")
    
    gabarito_geo4 = ["Brasil", "Argentina", "Uruguay"]
    opcoes_geo4 = ["Uruguay", "Brasil", "Argentina"]
    
    ordem_geo4 = sort_items(opcoes_geo4, key="sort_geo4")
    if st.button("Verificar Ordem Territorial", key="btn_geo4"):
        if ordem_geo4 == gabarito_geo4:
            st.success("¡Excelente! Brasil es el gigante, seguido por Argentina, y Uruguay es el más pequeño de los tres.")
            if "p_geo4_drag" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p_geo4_drag = True
        else:
            st.error("Incorrecto. Revisa el orden de los tamaños de cada país e intenta de nuevo.")
    st.divider()
   
with tab_turismo: 
    st.header("Turismo e Lugares Importantes")

    st.subheader("1. ¿En qué departamento se encuentran las famosas aguas termales?")
    res_geo4 = st.radio("Departamentos:", ["Salto y Paysandú", "Maldonado", "Rocha"], key="geo4")
    if st.button("Verificar resposta", key="bnt4"):
        if res_geo4 == "Salto y Paysandú":
            st.success("¡Eso! Es el lugar perfecto para relajarse.") 
            if f"p4_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p4_concluida = True
        else:
            st.error("Incorrecto. ¡Sigue intentando!")
    st.divider()

    st.subheader("2. ¿Qué océano baña las costas del Uruguay?")
    res_geo5 = st.selectbox("Elige el océano:", ["Seleccione", "Océano Pacífico", "Océano Atlántico"], key="geo5")
    if res_geo5 == "Océano Atlántico":
        st.success("¡Perfecto! Uruguay tiene playas increíbles sobre el Atlántico.")
        if f"p5_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p5_concluida = True
    elif res_geo5 != "Seleccione":
        st.error("Cerca, pero ese no es el océano correcto.")
    st.divider()

    st.subheader("3. ¿Dónde se encuentra el famoso monumento 'La Mano'?")
    res_tur3_mano = st.selectbox("Selecciona la playa:", ["Seleccione", "Playa Brava", "Playa Mansa", "Playa Honda"], key="geo_mano_original")
    if res_tur3_mano == "Playa Brava":
        st.success("¡Correcto! Es el símbolo más famoso de Punta del Este.")
        if "p_mano_original_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p_mano_original_concluida = True
    elif res_tur3_mano != "Seleccione":
        st.error("Incorrecto. ¡Está en la Playa Brava, donde el mar es más fuerte!")
    st.divider()

    st.subheader("4. 🖱️ ¡Desafío de Arrastrar! Ordena estos balnearios uruguayos de OESTE a ESTE (siguiendo la costa desde Montevideo):")
    st.caption("Dica: Arraste os blocos para ordenar e clique em verificar.")
    
    gabarito_tur4 = ["Atlántida", "Piriápolis", "Punta del Este", "Cabo Polonio"]
    opcoes_tur4 = ["Punta del Este", "Atlántida", "Cabo Polonio", "Piriápolis"]
    
    ordem_tur4 = sort_items(opcoes_tur4, key="sort_tur4")
    if st.button("Verificar Ordem das Cidades", key="btn_sort_tur4"):
        if ordem_tur4 == gabarito_tur4:
            st.success("¡Espectacular! Ordenaste la costa uruguaya a la perfección.")
            if "p_tur4_drag" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p_tur4_drag = True
        else:
            st.error("Incorrecto. El orden geográfico no es ese. ¡Mueve los bloques e intenta de nuevo!")
st.divider()
    

with tab_cultura:
    st.header("Cultura e Tradições")

    st.subheader("1 ¿Cuál es el baile y género musical más famoso de Uruguay y Argentina?")
    res_cult1 = st.radio("Oppciones:", ["Samba", "Tango", "Reggaetón"], key="cult1")
    if st.button("Verificar resposta", key="btn_cult1"):
        if res_cult1 == "Tango":
            st.success("¡Muy bien! El Tango es Patrimonio Cultural de la Humanidad.")
            if f"p6_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p6_concluida = True
        else:
            st.error("Incorrecto. Pista: Es un baile muy elegante y melancólico.")
    st.divider()

    st.subheader("2 ¿Cómo se llama la infusión de hierbas que los uruguayos beben a toda hora?")
    res_cult2 = st.selectbox("Oppciones:", ["Selecciones", "Café", "Té", "Mate"], key="cult2")
    if res_cult2 == "Mate":
        st.success("¡Exacto! El mate es el compañero inseparable de cada uruguayo.")
        if f"p7_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p7_concluida = True
    elif res_cult2 != "Selecciones":
        st.error("No es correcto. Pista: Se bebe en un recipiente especial con una bombilla.")
    st.divider()

    st.subheader("3 ¿Qué festival uruguayo es conocido por ser el más largo del mundo?")
    res_cult3 = st.radio("Oppciones:", ["Selecciones", "Carnaval", "Lollapalooza", "Fiesta de la Cerveza"], key="cult3")
    if st.button("Verificar resposta", key="btn_cult3"):
        if res_cult3 == "Carnaval":
            st.success("¡Correcto! El Carnaval uruguayo dura más de 40 días.")
            if f"p8_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p8_concluida = True
        else:
            st.error("Incorrecto. Pista: Tiene desfiles de Candombe y murgas.")
    st.divider()

    st.subheader("4. 🖱️ ¡Desafío de Arrastrar! Ordena los ingredientes tradicionales para armar un auténtico 'Chivito Uruguayo' (desde la base/pan hasta la tapa):")
    st.caption("Dica: Arraste os blocos para ordenar e clique em verificar.")
    
    gabarito_cult4 = ["Pan de abajo", "Filete de lomo de carne", "Jamón, queso y bife", "Pan de arriba"]
    opcoes_cult4 = ["Jamón, queso y bife", "Pan de arriba", "Pan de abajo", "Filete de lomo de carne"]
    
    ordem_cult4 = sort_items(opcoes_cult4, key="sort_cult4")
    if st.button("Verificar Receta del Chivito", key="btn_cult4"):
        if ordem_cult4 == gabarito_cult4:
            st.success("¡Perfecto! Así se arma un verdadero chivito uruguayo. ¡Buen provecho!")
            if "p_cult4_drag" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p_cult4_drag = True
        else:
            st.error("Incorrecto. ¡Ese sándwich se va a desarmar! Reordena los ingredientes correctamente.")
st.divider()

with tab_linguagem:
    st.header("Linguagem e Expressões")

    st.subheader(" ¿Cómo se le llama a los uruguayos de forma afectuosa?")
    res_cult4 = st.selectbox("Oppciones:", ["Selecciones", "Charrúas", "Gauchos", "Orientales"], key="cult4")
    if res_cult4 == "Orientales":
        st.success("¡Eso es! Viene del nombre oficial: República Oriental del Uruguay.")
        if f"p9_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p9_concluida = True
    elif res_cult4 != "Selecciones":
        st.error("Cerca, pero ese no es. Pista: Mira el nombre oficial del país.")
    st.divider()

    st.subheader('2. ¿Cuál es la forma correcta de decir "Eu gosto" en español?')
    res_gram1 = st.radio("Sellecione:", ["Yo gusto", "Me gusta", "Me gusto"], key="gram1")
    if st.button("Verificar resposta", key="btn_gram1"):
        if res_gram1 == "Me gusta":
            st.success("¡Perfecto! En español usamos el verbo gustar con 'me'.")
            if f"p11_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p11_concluida = True
        else:
            st.error("Incorrecto. Recuerda que en español no se dice 'Yo gusto'.")
    st.divider()

    st.subheader('3 ¿Cómo se dice "Bom dia" en español uruguayo?')
    res_gram3 = st.radio("Sellecione:", ["Buen día", "Buenos días", "Buenas mañanas"], key="gram3")
    if st.button("Verificar resposta", key="res_gram3"):
        if res_gram3 == "Buen día":
            st.success("¡Eso! En el Río de la Plata es muy común usar el singular 'Buen día'.")
            if f"p13_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p13_concluida = True
        else:
            st.error("Incorrecto. Pista: Aunque 'Buenos días' existe, los uruguayos prefieren la versión corta y singular.")
    st.divider()

    st.subheader("4. 🖱️ ¡Desafío de Arrastrar! Ordena los saludos en español según el momento del día (desde la mañana hasta la noche):")
    st.caption("Dica: Arraste os blocos para ordenar e clique em verificar.")
    
    gabarito_ling4 = ["Buen día", "Buenas tardes", "Buenas noches"]
    opcoes_ling4 = ["Buenas noches", "Buen día", "Buenas tardes"]
    
    ordem_ling4 = sort_items(opcoes_ling4, key="sort_ling4")
    if st.button("Verificar Saludos", key="btn_ling4"):
        if ordem_ling4 == gabarito_ling4:
            st.success("¡Impecable! El orden del tiempo y los saludos es totalmente correcto.")
            if "p_ling4_drag" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p_ling4_drag = True
        else:
            st.error("Incorrecto. Las horas del día no coinciden con los saludos. ¡Inténtalo de nuevo!")
st.divider()

with tab_curiosidades:
    st.header("Curiosidades")

    st.subheader("1 ¿Cuál es la comida típica que consiste en un sándwich de lomo?")
    res_cult5 = st.radio("Oppciones:", ["Hamburguesa", "Chivito", "Pancho"], key="cult5")
    if st.button("Verificar resposta", key="cult_button5"):
        if res_cult5 == "Chivito":
            st.success("¡Delicioso! El chivito es el plato rápido más famoso de Uruguay.")
            if f"p10_concluida" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p10_concluida = True
        elif res_cult5 != "Selecciones":
            st.error("Incorrecto. Pista: No es un perro caliente (pancho) ni una hamburguesa.")
    st.divider()

    st.subheader("2 Uruguay es un país ___ pequeño, pero tiene ___ cultura.")
    res_gram2 = st.selectbox("Oppciones:", ["Sellecione", "muy / mucha", "mucho / muy", "muy / muy"], key="gram2")
    if res_gram2 == "muy / mucha":
        st.success("¡Exacto! Usamos 'muy' antes de adjetivos y 'mucha' antes de sustantivos.")
        if f"p12_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p12_concluida = True
    elif res_gram2 != "Sellecione":
        st.error("¡Casi! Recuerda la regla de muy y mucho.")
    st.divider()

    st.subheader("3 Completa la frase: Yo ___ uruguayo y ahora ___ en Montevideo")
    res_gram4 = st.selectbox("Oppciones:", ["Sellecione", "soy / estoy", "estoy / soy", "soy / soy"], key="gram4")
    if res_gram4 == "soy / estoy":
        st.success("¡Muy bien! Usamos 'Soy' para nacionalidad y 'Estoy' para ubicación.")
        if f"p14_concluida" not in st.session_state:
            st.session_state.pontos += 1
            st.session_state.p14_concluida = True
    elif res_gram4 != "Sellecione":
        st.error("Incorrecto. Recuerda: Ser = permanente, Estar = ubicación temporal.")
    st.divider()

    st.subheader("4. 🖱️ ¡Desafío de Arrastrar! Ordena cronológicamente estos tres presidentes recientes de Uruguay (del más antiguo al más reciente):")
    st.caption("Dica: Arraste os blocos para ordenar e clique em verificar.")
    
    gabarito_cur4 = ["José Mujica (2010-2015)", "Tabaré Vázquez (2015-2020)", "Luis Lacalle Pou (2020-2025)"]
    opcoes_cur4 = ["Luis Lacalle Pou (2020-2025)", "José Mujica (2010-2015)", "Tabaré Vázquez (2015-2020)"]
    
    ordem_cur4 = sort_items(opcoes_cur4, key="sort_cur4")
    if st.button("Finalizar quiz", key="btn_cur4"):
        if ordem_cur4 == gabarito_cur4:
            st.success("¡Excelente memoria histórica! Ese es el orden exacto de los mandatos presidenciales.")
            if "p_cur4_drag" not in st.session_state:
                st.session_state.pontos += 1
                st.session_state.p_cur4_drag = True
            
            st.success("### ¡Misión Cumplida! 🇺🇾")
            st.write("""
¡Enhorabuena! Has completado todas las secciones del quiz sobre Uruguay. 
Ahora conoces mucho mejor la geografía, la cultura y el lenguaje de este increíble país. 
¡Gracias por participar!
""")
            st.balloons()
        else:
            st.error("Incorrecto. Las fechas no están en orden cronológico. ¡Mueve los bloques de presidente!")
    st.divider()
with tab_resultado:
    st.header("🏆 Sua Nota Final")
    st.metric("Pontuação Total", f"{st.session_state.pontos} / 15")
    
    if st.session_state.pontos == 15:
        st.balloons()
        st.success("Nota: A+! 👑 Você é um verdadeiro uruguaio, tchê! Nível excelente no quiz.")
    elif st.session_state.pontos >= 10:
        st.info("Nota: B! 👍 Ótima tentativa! Você tem uma bagagem de conhecimento muito boa.")
    elif st.session_state.pontos >=5:
        st.warning("Nota: C! 📚 Dá para melhorar! Falta só mais um pouquinho de prática.")
    else:
        st.error("Nota: D! 📋 Tente novamente! Revise as abas anteriores para aprender mais sobre o país.")

st.sidebar.title("🏆 Mi Progreso")
st.sidebar.metric("Pontuação Total", st.session_state.pontos)