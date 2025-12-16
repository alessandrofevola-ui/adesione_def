import streamlit as st

def main():
    st.set_page_config(page_title="Calcolatore Premi PLURIASS", layout="centered")

    # Intestazione
    st.title("🏫 Calcolatore Premi PLURIASS")
    st.markdown("""
    Questo strumento aiuta a verificare i conteggi per il **Modulo comunicazione dati definitivi e calcolo premio**.
    Scegli la formula assicurativa adottata dal tuo Istituto.
    """)

    # Selezione della Formula
    tipo_formula = st.radio(
        "Seleziona la Formula Assicurativa:",
        ("FORMULA 1 (Sezioni separate)", "FORMULA FULL COVER (Popolazione totale)")
    )

    st.markdown("---")

    # LOGICA PER FORMULA 1 
    if tipo_formula == "FORMULA 1 (Sezioni separate)":
        st.subheader("📝 FORMULA 1")
        st.info("Compilare i campi indicando i valori riguardanti la formula assicurativa scelta.")

        # --- SEZIONE ALUNNI ---
        st.markdown("### Sezione Alunni")
        col1, col2 = st.columns(2)
        
        with col1:
            quota_alunni = st.number_input("Quota premio per alunno (€)", min_value=0.0, format="%.2f")
            alunni_iscritti = st.number_input("A) Numero alunni iscritti", min_value=0, step=1)
        
        with col2:
            # Voce B
            alunni_h = st.number_input("B) Numero Alunni H (Gratuiti)", min_value=0, step=1, help="Assicurati senza versamento di premio")
            # Voce C - CORRETTO: Inserimento percentuale
            perc_tolleranza_alunni = st.number_input("C) Tolleranza (%)", min_value=0.0, max_value=100.0, step=0.1, help="Inserire la percentuale di tolleranza prevista")

        # Calcolo Alunni:
        # 1. Base netta (Iscritti - H)
        base_netta_alunni = alunni_iscritti - alunni_h
        if base_netta_alunni < 0: base_netta_alunni = 0
        
        # 2. Calcolo numero tolleranza da percentuale
        # Arrotondiamo all'intero più vicino matematicamente
        num_tolleranza_alunni = int(round(base_netta_alunni * (perc_tolleranza_alunni / 100)))
        
        # 3. Paganti finali
        alunni_paganti = base_netta_alunni - num_tolleranza_alunni
        if alunni_paganti < 0: alunni_paganti = 0
        
        totale_premio_alunni = alunni_paganti * quota_alunni

        st.success(f"""
        **Risultato Sezione Alunni:**
        * Base Netta (A - B): {base_netta_alunni}
        * Sconto Tolleranza ({perc_tolleranza_alunni}%): -{num_tolleranza_alunni} alunni
        * **Alunni Paganti finali:** **{alunni_paganti}**
        * **Premio Complessivo Alunni: € {totale_premio_alunni:,.2f}**
        """)

        st.markdown("---")

        # --- SEZIONE PERSONALE SCOLASTICO ---
        st.markdown("### Sezione Personale Scolastico")
        st.caption("Copertura con adesione numerica.")
        
        col3, col4 = st.columns(2)
        with col3:
            quota_personale = st.number_input("Quota premio per personale (€)", min_value=0.0, format="%.2f")
            # Voce D
            docenti_sostegno = st.number_input("D) Docenti di sostegno (Gratuiti)", min_value=0, step=1)
        
        with col4:
            totale_personale_input = st.number_input("Numero Totale Personale in servizio", min_value=0, step=1)
            
            # Qui non c'è tolleranza esplicita nel modulo per la Formula 1 Personale, 
            # ma calcoliamo i paganti netti come da prassi (Totale - Sostegno)
            st.caption(f"Personale pagante calcolato: {max(0, totale_personale_input - docenti_sostegno)}")

        # Calcolo Personale
        personale_pagante = totale_personale_input - docenti_sostegno
        if personale_pagante < 0: personale_pagante = 0
        totale_premio_personale = personale_pagante * quota_personale

        st.success(f"""
        **Risultato Sezione Personale:**
        * Personale Pagante (Totale - Sostegno): **{personale_pagante}**
        * Premio Complessivo Personale: **€ {totale_premio_personale:,.2f}**
        """)

        # --- TOTALE GENERALE FORMULA 1 ---
        st.metric(label="TOTALE GENERALE DA VERSARE (Alunni + Personale)", value=f"€ {totale_premio_alunni + totale_premio_personale:,.2f}")


    # LOGICA PER FORMULA FULL COVER 
    else:
        st.subheader("💎 FORMULA FULL COVER")
        st.info("Copertura assicurativa tutta la popolazione scolastica.")

        col1, col2 = st.columns(2)
        
        with col1:
            quota_full = st.number_input("Quota premio pro capite (€)", min_value=0.0, format="%.2f")
            # Voce A
            num_A = st.number_input("A) Numero alunni iscritti", min_value=0, step=1)
            # Voce B
            num_B = st.number_input("B) Totale personale scolastico (DS, DSGA, Docenti, ATA)", min_value=0, step=1)

        with col2:
            # Voce C, D
            num_C = st.number_input("C) Numero Alunni H (Gratuiti)", min_value=0, step=1)
            num_D = st.number_input("D) Docenti di sostegno (Gratuiti)", min_value=0, step=1)
            # Voce E - CORRETTO: Inserimento percentuale
            perc_tolleranza_full = st.number_input("E) Tolleranza (%)", min_value=0.0, max_value=100.0, step=0.1, help="Inserire la percentuale di tolleranza prevista")

        # Calcolo Full Cover
        # 1. Totale popolazione lorda
        totale_popolazione = num_A + num_B
        
        # 2. Base netta (Popolazione - Gratuiti H - Gratuiti Sostegno)
        base_netta_full = totale_popolazione - num_C - num_D
        if base_netta_full < 0: base_netta_full = 0

        # 3. Calcolo numero tolleranza da percentuale
        # Arrotondiamo all'intero più vicino
        num_tolleranza_calcolata = int(round(base_netta_full * (perc_tolleranza_full / 100)))

        # 4. Paganti finali
        totale_paganti_full = base_netta_full - num_tolleranza_calcolata
        if totale_paganti_full < 0: totale_paganti_full = 0
        
        premio_totale_full = totale_paganti_full * quota_full

        st.markdown("---")
        st.write(f"**Dettaglio Calcoli:**")
        st.write(f"- Totale Popolazione (A+B): {totale_popolazione}")
        st.write(f"- Gratuiti (C+D): {num_C + num_D}")
        st.write(f"- Base per calcolo tolleranza: {base_netta_full}")
        
        st.success(f"""
        **Risultato Formula Full Cover:**
        * Sconto Tolleranza ({perc_tolleranza_full}% su {base_netta_full}): -{num_tolleranza_calcolata} unità
        * **Totale Paganti Finali: {totale_paganti_full}**
        """)
        
        st.metric(label="PREMIO COMPLESSIVO DA VERSARE", value=f"€ {premio_totale_full:,.2f}")

    # --- FOOTER E PROMEMORIA ---
    st.markdown("---")
    st.warning("⚠️ **Promemoria Scadenze e Dati**")
    st.markdown("""
    * **Invio Modulo:** Entro 60gg dalla data di decorrenza contrattuale via mail a `supportoscuole@pluriass.info`.
    * **Pagamento:** Entro 90 giorni dalla decorrenza contrattuale.
    * **IBAN:** IT 17 T 03268 10100 053903935661 (Banca Sella) intestato a PLURIASS S.r.l..
    * **Causale:** Indicare il codice CIG e il Codice Univoco se richiesti per la fattura elettronica.
    """)

if __name__ == "__main__":
    main()