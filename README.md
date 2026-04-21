# 📈 Dashboard Educativo de Inversión Pasiva

Herramienta web educativa para aprender los fundamentos de la inversión pasiva indexada: ETFs, interés compuesto, Dollar Cost Averaging (DCA) y planificación de jubilación.

## 🎯 Qué hace

- **Calculadora de interés compuesto** con gráfico de evolución mes a mes.
- **Simulador DCA** con datos históricos reales de Yahoo Finance.
- **Comparador de ETFs** (VOO, VTI, QQQ, VT, VWCE, IWDA, SPY).
- **Calculadora de jubilación** para calcular el aporte mensual necesario.
- **Sección educativa** con conceptos clave explicados desde cero.

## 🛠 Stack técnico

- **Python 3.12+**
- **Streamlit** — framework web
- **yfinance** — datos de mercado
- **Plotly** — gráficos interactivos
- **Pandas / NumPy** — cálculos

## 🚀 Cómo correrlo localmente (opcional)

```bash
pip install -r requirements.txt
streamlit run app.py
```

Se abre en `http://localhost:8501`.

## ☁️ Despliegue en Railway

Este proyecto está listo para desplegar en Railway. Railway detecta automáticamente:
- `requirements.txt` para instalar dependencias.
- `Procfile` para saber qué comando ejecutar.
- `runtime.txt` para usar Python 3.12.

## ⚠️ Disclaimer

Este dashboard es **educativo**. No es asesoría financiera. Los rendimientos pasados no garantizan rendimientos futuros. Invierte solo dinero que puedas permitirte perder.

## 📝 Licencia

MIT — úsalo, modifícalo, compártelo.
