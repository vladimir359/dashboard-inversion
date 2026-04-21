"""
Dashboard Educativo de Inversion Pasiva
Autor: Tu nombre aqui
Descripcion: Herramienta educativa para entender inversion pasiva, ETFs,
interes compuesto y DCA (Dollar Cost Averaging).
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import yfinance as yf

# ==========================================
# CONFIGURACION DE LA PAGINA
# ==========================================
st.set_page_config(
    page_title="Dashboard Inversion Pasiva",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# TITULO PRINCIPAL
# ==========================================
st.title("📈 Dashboard Educativo de Inversion Pasiva")
st.markdown(
    "**Herramienta para aprender a invertir sin especular.** "
    "Esto NO es asesoria financiera, es educacion."
)

# ==========================================
# MENU LATERAL (SIDEBAR)
# ==========================================
st.sidebar.title("🧭 Navegacion")
seccion = st.sidebar.radio(
    "Elige una seccion:",
    [
        "🏠 Inicio",
        "💰 Calculadora de Interes Compuesto",
        "📅 Simulador DCA (Dollar Cost Averaging)",
        "📊 Comparador de ETFs (datos reales)",
        "🎯 Calculadora de Jubilacion",
        "📚 Educacion: Conceptos Clave"
    ]
)

# ==========================================
# SECCION: INICIO
# ==========================================
if seccion == "🏠 Inicio":
    st.header("Bienvenido 👋")
    st.markdown("""
    Este dashboard te ayuda a entender **la estrategia de inversion mas
    exitosa de la historia para personas normales**: la inversion pasiva
    indexada.

    ### 🎯 ¿Que vas a encontrar aqui?

    - **Calculadora de Interes Compuesto:** descubre como crece tu dinero con el tiempo.
    - **Simulador DCA:** que habria pasado si hubieras invertido X cantidad al mes en un ETF real.
    - **Comparador de ETFs:** datos historicos reales de VOO, VTI, VWCE, QQQ y mas.
    - **Calculadora de Jubilacion:** cuanto tienes que ahorrar al mes para llegar a tu meta.
    - **Educacion:** conceptos clave explicados desde cero.

    ### ⚠️ Aviso importante

    Este dashboard es **educativo**. No te dice que comprar ni cuando.
    La rentabilidad pasada no garantiza rentabilidad futura. Invierte solo dinero
    que puedas permitirte perder.

    ### 📖 Regla de oro del inversor pasivo

    > "La bolsa es un mecanismo para transferir dinero del impaciente al paciente."
    > — Warren Buffett

    Empieza por la **Calculadora de Interes Compuesto** en el menu lateral.
    """)

# ==========================================
# SECCION: INTERES COMPUESTO
# ==========================================
elif seccion == "💰 Calculadora de Interes Compuesto":
    st.header("💰 Calculadora de Interes Compuesto")
    st.markdown(
        "Descubre como crece tu dinero a lo largo del tiempo cuando los "
        "intereses **generan mas intereses**."
    )

    col1, col2 = st.columns(2)

    with col1:
        capital_inicial = st.number_input(
            "💵 Capital inicial (USD)",
            min_value=0,
            max_value=1_000_000,
            value=1000,
            step=100,
            help="Cuanto dinero metes al principio"
        )
        aporte_mensual = st.number_input(
            "📆 Aporte mensual (USD)",
            min_value=0,
            max_value=10_000,
            value=200,
            step=50,
            help="Cuanto metes cada mes. Pon 0 si solo quieres simular el capital inicial."
        )

    with col2:
        rentabilidad = st.slider(
            "📈 Rentabilidad anual esperada (%)",
            min_value=1.0,
            max_value=15.0,
            value=8.0,
            step=0.5,
            help="El S&P 500 ha dado ~10% anual historico. Ser conservador = 7-8%."
        )
        anios = st.slider(
            "⏳ Anios de inversion",
            min_value=1,
            max_value=50,
            value=20,
            step=1
        )

    # Calculo del interes compuesto mes a mes
    meses = anios * 12
    tasa_mensual = (rentabilidad / 100) / 12

    saldos = []
    aportaciones_acumuladas = []
    saldo = capital_inicial
    aportado = capital_inicial

    for mes in range(meses + 1):
        saldos.append(saldo)
        aportaciones_acumuladas.append(aportado)
        # Aplicar rentabilidad mensual
        saldo = saldo * (1 + tasa_mensual) + aporte_mensual
        aportado = aportado + aporte_mensual

    # Ajuste: el ultimo valor de saldo es despues del ultimo aporte, lo quitamos
    saldos = saldos[:meses + 1]
    aportaciones_acumuladas = aportaciones_acumuladas[:meses + 1]

    # Metricas finales
    total_aportado = capital_inicial + (aporte_mensual * meses)
    saldo_final = saldos[-1]
    ganancia = saldo_final - total_aportado

    st.markdown("### 📊 Resultados")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("💵 Total aportado", f"${total_aportado:,.0f}")
    col_b.metric("💰 Saldo final", f"${saldo_final:,.0f}")
    col_c.metric(
        "📈 Ganancia por intereses",
        f"${ganancia:,.0f}",
        f"{(ganancia/total_aportado*100 if total_aportado > 0 else 0):.1f}%"
    )

    # Grafico
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=list(range(len(saldos))),
        y=saldos,
        mode='lines',
        name='Saldo total (con intereses)',
        line=dict(color='#00cc96', width=3),
        fill='tozeroy',
        fillcolor='rgba(0, 204, 150, 0.1)'
    ))
    fig.add_trace(go.Scatter(
        x=list(range(len(aportaciones_acumuladas))),
        y=aportaciones_acumuladas,
        mode='lines',
        name='Solo aportaciones (sin intereses)',
        line=dict(color='#ef553b', width=2, dash='dash')
    ))
    fig.update_layout(
        title="Evolucion de tu inversion mes a mes",
        xaxis_title="Mes",
        yaxis_title="USD",
        hovermode='x unified',
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)

    # Regla del 72
    if rentabilidad > 0:
        anios_duplicar = 72 / rentabilidad
        st.info(
            f"📌 **Regla del 72:** con una rentabilidad del {rentabilidad}% anual, "
            f"tu dinero se duplica aproximadamente cada **{anios_duplicar:.1f} anios**."
        )

# ==========================================
# SECCION: DCA
# ==========================================
elif seccion == "📅 Simulador DCA (Dollar Cost Averaging)":
    st.header("📅 Simulador DCA — Que habria pasado si...")
    st.markdown("""
    **DCA (Dollar Cost Averaging)** = comprar la misma cantidad de dolares
    en un activo cada cierto tiempo, sin intentar adivinar si el precio va a subir o bajar.

    Aqui simulamos con **datos historicos reales de Yahoo Finance**.
    """)

    col1, col2 = st.columns(2)

    with col1:
        ticker = st.selectbox(
            "📊 ETF a simular",
            ["VOO", "VTI", "QQQ", "SPY", "VT", "VWCE.DE", "IWDA.AS"],
            help="VOO=S&P500, VTI=Total USA, QQQ=Nasdaq100, VT=Global, VWCE=Global(EUR)"
        )
        aporte = st.number_input(
            "💵 Aporte mensual (USD)",
            min_value=10,
            max_value=10000,
            value=200,
            step=50
        )

    with col2:
        fecha_inicio = st.date_input(
            "📅 Fecha de inicio",
            value=datetime(2015, 1, 1),
            min_value=datetime(2000, 1, 1),
            max_value=datetime.now()
        )
        fecha_fin = st.date_input(
            "📅 Fecha de fin",
            value=datetime.now(),
            min_value=datetime(2000, 1, 1),
            max_value=datetime.now()
        )

    if st.button("🚀 Simular", type="primary"):
        with st.spinner("Descargando datos historicos..."):
            try:
                datos = yf.download(
                    ticker,
                    start=fecha_inicio,
                    end=fecha_fin,
                    progress=False,
                    auto_adjust=True
                )

                if datos.empty:
                    st.error(f"No se encontraron datos para {ticker} en ese rango.")
                else:
                    # Tomar precio del primer dia de cada mes
                    precios_mes = datos['Close'].resample('MS').first().dropna()

                    if isinstance(precios_mes, pd.DataFrame):
                        precios_mes = precios_mes.iloc[:, 0]

                    participaciones_totales = 0
                    invertido_total = 0
                    valor_cartera = []
                    invertido_acum = []

                    for fecha, precio in precios_mes.items():
                        participaciones_compradas = aporte / precio
                        participaciones_totales += participaciones_compradas
                        invertido_total += aporte
                        valor_cartera.append(participaciones_totales * precio)
                        invertido_acum.append(invertido_total)

                    valor_final = valor_cartera[-1] if valor_cartera else 0
                    ganancia_total = valor_final - invertido_total
                    rentabilidad_pct = (ganancia_total / invertido_total * 100) if invertido_total > 0 else 0

                    st.success("✅ Simulacion completada")

                    col_x, col_y, col_z = st.columns(3)
                    col_x.metric("💵 Total invertido", f"${invertido_total:,.0f}")
                    col_y.metric("💰 Valor final", f"${valor_final:,.0f}")
                    col_z.metric("📈 Rentabilidad", f"${ganancia_total:,.0f}", f"{rentabilidad_pct:.1f}%")

                    # Grafico
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=precios_mes.index,
                        y=valor_cartera,
                        mode='lines',
                        name='Valor de tu cartera',
                        line=dict(color='#00cc96', width=3)
                    ))
                    fig.add_trace(go.Scatter(
                        x=precios_mes.index,
                        y=invertido_acum,
                        mode='lines',
                        name='Total invertido',
                        line=dict(color='#ef553b', width=2, dash='dash')
                    ))
                    fig.update_layout(
                        title=f"DCA en {ticker}: ${aporte}/mes",
                        xaxis_title="Fecha",
                        yaxis_title="USD",
                        hovermode='x unified',
                        height=500
                    )
                    st.plotly_chart(fig, use_container_width=True)

                    st.info(
                        "💡 **Lee con atencion:** Esto es lo que HABRIA pasado si hubieras "
                        "hecho DCA en ese ETF durante ese periodo. La rentabilidad pasada "
                        "NO garantiza rentabilidad futura."
                    )
            except Exception as e:
                st.error(f"Error al descargar datos: {e}")

# ==========================================
# SECCION: COMPARADOR DE ETFs
# ==========================================
elif seccion == "📊 Comparador de ETFs (datos reales)":
    st.header("📊 Comparador de ETFs")
    st.markdown(
        "Compara la evolucion historica de varios ETFs para entender "
        "sus diferencias de rentabilidad y volatilidad."
    )

    etfs_disponibles = {
        "VOO (S&P 500 - 500 mayores EEUU)": "VOO",
        "VTI (Total mercado EEUU)": "VTI",
        "QQQ (Nasdaq 100 - tech)": "QQQ",
        "VT (Todo el mundo)": "VT",
        "VWCE (Global en EUR)": "VWCE.DE",
        "IWDA (Developed markets)": "IWDA.AS",
        "SPY (S&P 500 alternativo)": "SPY",
    }

    seleccionados = st.multiselect(
        "Elige ETFs a comparar (maximo 4)",
        list(etfs_disponibles.keys()),
        default=["VOO (S&P 500 - 500 mayores EEUU)", "QQQ (Nasdaq 100 - tech)"],
        max_selections=4
    )

    anios_historial = st.slider("Anios de historial", 1, 15, 5)

    if seleccionados and st.button("📈 Comparar", type="primary"):
        with st.spinner("Descargando datos..."):
            fecha_inicio = datetime.now() - pd.DateOffset(years=anios_historial)

            fig = go.Figure()
            tabla_rent = []

            for nombre in seleccionados:
                ticker = etfs_disponibles[nombre]
                try:
                    datos = yf.download(
                        ticker,
                        start=fecha_inicio,
                        progress=False,
                        auto_adjust=True
                    )
                    if not datos.empty:
                        precios = datos['Close']
                        if isinstance(precios, pd.DataFrame):
                            precios = precios.iloc[:, 0]

                        # Normalizar a base 100
                        normalizado = (precios / precios.iloc[0]) * 100

                        fig.add_trace(go.Scatter(
                            x=normalizado.index,
                            y=normalizado.values,
                            mode='lines',
                            name=ticker,
                            line=dict(width=2)
                        ))

                        rent_total = (precios.iloc[-1] / precios.iloc[0] - 1) * 100
                        rent_anual = ((precios.iloc[-1] / precios.iloc[0]) ** (1 / anios_historial) - 1) * 100

                        tabla_rent.append({
                            "ETF": ticker,
                            "Rentabilidad total": f"{rent_total:.1f}%",
                            "Rentabilidad anual": f"{rent_anual:.1f}%"
                        })
                except Exception as e:
                    st.warning(f"No se pudo cargar {ticker}: {e}")

            fig.update_layout(
                title=f"Comparativa (base 100) - ultimos {anios_historial} anios",
                xaxis_title="Fecha",
                yaxis_title="Valor normalizado (base 100)",
                hovermode='x unified',
                height=500
            )
            st.plotly_chart(fig, use_container_width=True)

            if tabla_rent:
                st.markdown("### 📋 Tabla de rentabilidades")
                st.dataframe(pd.DataFrame(tabla_rent), use_container_width=True, hide_index=True)

# ==========================================
# SECCION: JUBILACION
# ==========================================
elif seccion == "🎯 Calculadora de Jubilacion":
    st.header("🎯 Calculadora de Jubilacion")
    st.markdown(
        "Cuanto necesitas ahorrar al mes para llegar a tu meta en la jubilacion."
    )

    col1, col2 = st.columns(2)
    with col1:
        edad_actual = st.number_input("Edad actual", 18, 70, 30)
        edad_jubilacion = st.number_input("Edad de jubilacion", edad_actual + 1, 85, 65)
    with col2:
        meta = st.number_input("Meta a alcanzar (USD)", 10000, 10_000_000, 500_000, step=10_000)
        rent = st.slider("Rentabilidad anual esperada (%)", 1.0, 12.0, 7.0, 0.5)

    anios_hasta = edad_jubilacion - edad_actual
    meses_hasta = anios_hasta * 12
    tasa_mens = (rent / 100) / 12

    # Formula de anualidad futura: M = VF * r / ((1+r)^n - 1)
    if tasa_mens > 0 and meses_hasta > 0:
        aporte_necesario = meta * tasa_mens / (((1 + tasa_mens) ** meses_hasta) - 1)
    else:
        aporte_necesario = meta / meses_hasta if meses_hasta > 0 else 0

    total_aportado = aporte_necesario * meses_hasta
    ganancia_total = meta - total_aportado

    st.markdown("### 📊 Resultado")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("📅 Aporte mensual necesario", f"${aporte_necesario:,.0f}")
    col_b.metric("💵 Total aportado", f"${total_aportado:,.0f}")
    col_c.metric("📈 Ganancia por intereses", f"${ganancia_total:,.0f}")

    st.info(
        f"💡 Si ahorras **${aporte_necesario:,.0f} al mes** durante **{anios_hasta} anios** "
        f"con una rentabilidad del **{rent}% anual**, llegaras a tu meta de **${meta:,.0f}**."
    )

# ==========================================
# SECCION: EDUCACION
# ==========================================
elif seccion == "📚 Educacion: Conceptos Clave":
    st.header("📚 Conceptos Clave del Inversor Pasivo")

    with st.expander("🔹 ¿Que es un ETF?"):
        st.markdown("""
        **ETF = Exchange Traded Fund (Fondo Cotizado en Bolsa).**

        Es una "cesta" de muchas acciones que compras como si fuera una sola.

        **Ejemplo:** en vez de comprar Apple, Microsoft, Google, Amazon... por separado,
        compras UNA accion del **VOO** y tienes un pedacito de las 500 empresas mas grandes de EEUU.

        **Ventajas:**
        - Diversificacion instantanea
        - Comisiones bajisimas (0.03%-0.20% anual)
        - Liquidez total (lo compras y vendes como una accion)
        """)

    with st.expander("🔹 ¿Que es el interes compuesto?"):
        st.markdown("""
        **Interes compuesto** = cuando los intereses que ganas tambien generan mas intereses.

        **Ejemplo:**
        - Ano 1: $1,000 al 8% = $1,080
        - Ano 2: $1,080 al 8% = $1,166 (ganaste intereses sobre $1,080, no sobre $1,000)
        - Ano 30: $1,000 se convierten en $10,062

        **Einstein lo llamo "la octava maravilla del mundo".**

        El tiempo es tu mejor amigo. Empezar con poco pero pronto > empezar con mucho pero tarde.
        """)

    with st.expander("🔹 ¿Que es DCA (Dollar Cost Averaging)?"):
        st.markdown("""
        **DCA** = comprar la misma cantidad de dolares en un activo cada cierto tiempo,
        independientemente del precio.

        **Ventaja:** eliminas el estres de "adivinar" cuando entrar. A veces compras caro,
        a veces barato, pero el promedio tiende a ser bueno a largo plazo.

        **Ejemplo:** metes $200 en VOO el dia 1 de cada mes. Siempre. Sin mirar noticias,
        sin ver el precio. Disciplina > emocion.
        """)

    with st.expander("🔹 ¿Acumulativo vs Distributivo?"):
        st.markdown("""
        - **Acumulativo (Acc):** los dividendos se reinvierten automaticamente dentro del ETF.
          Mejor para crecimiento y para no pagar impuestos cada ano en Europa.
        - **Distributivo (Dist):** los dividendos te los pagan en efectivo cada trimestre.
          Mejor si quieres ingresos pasivos.

        **Para la mayoria en fase de acumulacion (juventud-madurez): Acumulativo.**
        """)

    with st.expander("🔹 ¿Que es el TER?"):
        st.markdown("""
        **TER = Total Expense Ratio** = comision anual que te cobra el ETF.

        - Buenos: 0.03% - 0.20%
        - Aceptables: 0.20% - 0.40%
        - Caros: > 0.40%

        **VOO cobra 0.03%. VWCE cobra 0.22%. Fondos activos suelen cobrar 1.5%-2%.**

        Con el interes compuesto, una diferencia de 1% anual en comisiones = 20-30%
        menos de patrimonio a 30 anos.
        """)

    with st.expander("🔹 ¿Los 3 ETFs que deberias conocer?"):
        st.markdown("""
        | ETF | Expone a | TER | Tipo |
        |-----|----------|-----|------|
        | **VOO** | 500 mayores empresas EEUU | 0.03% | Dist |
        | **VTI** | Todo el mercado EEUU (~4000) | 0.03% | Dist |
        | **VWCE** | Todo el mundo (~3700) | 0.22% | Acc |

        **Regla simple para empezar:** si eres europeo, VWCE. Si tienes acceso a brokers USA, VTI o VOO.
        """)

    with st.expander("🔹 Los 3 errores mas comunes del principiante"):
        st.markdown("""
        1. **Intentar adivinar el mercado** (market timing). Estadisticamente pierdes.
        2. **Vender en panico durante las caidas.** Las caidas son normales (-30% cada 5-10 anios).
        3. **Saltar de estrategia constantemente.** La consistencia > la "estrategia perfecta".
        """)

    with st.expander("🔹 La regla de oro"):
        st.markdown("""
        > "Time in the market beats timing the market."
        > — Peter Lynch

        Traduccion: **estar invertido mucho tiempo** le gana a **intentar adivinar el mejor momento**.

        El 90% de los traders profesionales pierde contra un ETF indexado a 15 anos.
        Si ellos no pueden, tu tampoco. Y eso esta bien: no necesitas ganarle al mercado,
        solo necesitas estar dentro.
        """)

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown(
    "⚠️ **Disclaimer:** Este dashboard es educativo. No es asesoria financiera. "
    "Los rendimientos pasados no garantizan rendimientos futuros. "
    "Invierte solo dinero que puedas permitirte perder."
)
