import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(page_title="Simulatore Metodo ALLINEA", page_icon="📈")

# --- TITOLO E INTRODUZIONE ---
st.title("🛡️ Simulatore di Longevità Patrimoniale")
st.markdown("""
Questo strumento ti aiuta a capire come il tuo patrimonio reagirà alle tue esigenze di vita future.
L'obiettivo è verificare se le tue risorse sono **ALLINEATE** ai tuoi progetti di vita.
""")

st.divider()

# --- SIDEBAR (INPUT DEL CLIENTE) ---
st.sidebar.header("I tuoi Parametri")

patrimonio_iniziale = st.sidebar.number_input(
    "Patrimonio Investibile (€)", 
    min_value=50000, 
    value=500000, 
    step=10000,
    help="Il capitale che intendi dedicare a questo obiettivo."
)

prelievo_mensile = st.sidebar.number_input(
    "Rendita Mensile Desiderata (€)", 
    min_value=500, 
    value=2000, 
    step=100,
    help="Quanto vuoi prelevare ogni mese dal tuo capitale per integrare le entrate."
)

anni_durata = st.sidebar.slider("Orizzonte Temporale (Anni)", 10, 40, 25)

st.sidebar.subheader("Scenario di Mercato")
rendimento_annuo = st.sidebar.slider("Rendimento Medio Atteso (%)", 0.0, 8.0, 4.0, 0.1)
inflazione = st.sidebar.slider("Inflazione Stimata (%)", 0.0, 10.0, 2.5, 0.1)

# --- MOTORE DI CALCOLO ---
capitale = []
anni = list(range(anni_durata + 1))
saldo_corrente = patrimonio_iniziale
prelievo_annuo = prelievo_mensile * 12

# Anno 0
capitale.append(saldo_corrente)

esaurito_anno = None

for i in range(1, anni_durata + 1):
    # Rivalutazione del capitale
    saldo_corrente = saldo_corrente * (1 + (rendimento_annuo / 100))
    # Sottrazione del prelievo (indicizzato all'inflazione)
    saldo_corrente = saldo_corrente - prelievo_annuo
    
    # Aggiorno il prelievo per l'anno successivo in base all'inflazione
    prelievo_annuo = prelievo_annuo * (1 + (inflazione / 100))
    
    # Registro il dato (se va sotto zero, lo segno a zero per il grafico)
    if saldo_corrente <= 0:
        if esaurito_anno is None:
            esaurito_anno = i
        capitale.append(0)
    else:
        capitale.append(saldo_corrente)

# Creazione DataFrame per il grafico
df = pd.DataFrame({
    "Anno": anni,
    "Patrimonio": capitale
})

# --- OUTPUT GRAFICO ---
st.subheader("Proiezione del Tuo Benessere Economico")

# Grafico interattivo
fig = px.area(
    df, 
    x="Anno", 
    y="Patrimonio", 
    title="Evoluzione del Capitale nel Tempo",
    labels={"Patrimonio": "Capitale Residuo (€)", "Anno": "Anni trascorsi"},
    color_discrete_sequence=["#2E86C1"] # Un blu professionale
)
st.plotly_chart(fig, use_container_width=True)

# --- RESPONSO METODO ALLINEA ---
st.subheader("Analisi del Consulente")

if esaurito_anno:
    st.error(f"⚠️ **Attenzione:** Con questo stile di vita, il capitale si esaurirà tra **{esaurito_anno} anni**.")
    st.markdown("""
    Il tuo piano attuale presenta dei rischi di longevità. 
    Per garantire il tuo benessere futuro, è necessario agire su una di queste leve:
    1. Ottimizzare il rendimento del portafoglio.
    2. Rivedere la pianificazione dei flussi di uscita.
    """)
    st.button("Richiedi una sessione 'ALLINEA' per correggere il piano")
else:
    st.success(f"✅ **Ottimo:** Il tuo piano è sostenibile per tutti i {anni_durata} anni selezionati.")
    st.markdown(f"Alla fine del periodo avrai ancora un capitale stimato di **€ {int(capitale[-1]):,}**.")
    st.info("Anche se il piano sembra solido, l'inflazione è una variabile silenziosa. Monitoriamola insieme.")

st.divider()
st.caption("Disclaimer: Questa simulazione ha scopo puramente illustrativo e non costituisce sollecitazione al risparmio.")