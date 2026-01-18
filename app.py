import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import date, timedelta

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="ASX Stock Dashboard", layout="wide")
st.title("📈 ASX Growth Stock Screener")

# --- BARRA LATERAL (SIDEBAR) ---
st.sidebar.header("Configuración")

# Input para el Ticker (Símbolo de la acción)
# Nota: Las acciones de Australia necesitan el sufijo .AX
ticker = st.sidebar.text_input("Símbolo (Ticker)", value="XRO.AX")

# Selector de fechas
start_date = st.sidebar.date_input("Fecha de inicio", value=date.today() - timedelta(days=365))
end_date = st.sidebar.date_input("Fecha de fin", value=date.today())

# Botón para actualizar
if st.sidebar.button("Analizar Acción"):
    
    # --- DESCARGA DE DATOS ---
    try:
        # Usamos st.spinner para mostrar que está cargando
        with st.spinner('Descargando datos de Yahoo Finance...'):
            df = yf.download(ticker, start=start_date, end=end_date)
        
        if df.empty:
            st.error(f"No se encontraron datos para {ticker}. Verifica el símbolo.")
        else:
            # --- CÁLCULO DE INDICADORES ---
            # Media Móvil de 50 días (Tendencia a corto plazo)
            df['SMA_50'] = df['Close'].rolling(window=50).mean()
            
            # --- MOSTRAR MÉTRICAS ---
            st.subheader(f"Análisis de: {ticker.upper()}")
            
            col1, col2, col3 = st.columns(3)
            
            # CORRECCIÓN: Convertimos explícitamente a float para evitar errores de formato
            current_price = float(df['Close'].iloc[-1])
            prev_price = float(df['Close'].iloc[-2])
            delta = current_price - prev_price
            
            # Para High y Low, usamos .max() y .min() y convertimos a float por seguridad
            high_price = float(df['High'].max())
            low_price = float(df['Low'].min())
            
            # Tarjeta de métrica nativa de Streamlit
            col1.metric("Precio Actual", f"${current_price:.2f}", f"{delta:.2f}")
            col2.metric("Máximo (Periodo)", f"${high_price:.2f}")
            col3.metric("Mínimo (Periodo)", f"${low_price:.2f}")

            # --- GRÁFICO INTERACTIVO (PLOTLY) ---
            st.markdown("### Evolución de Precio y Tendencia")
            
            fig = go.Figure()

            # 1. Gráfico de Velas (Candlestick)
            fig.add_trace(go.Candlestick(
                x=df.index,
                open=df['Open'], high=df['High'],
                low=df['Low'], close=df['Close'],
                name='Precio Mercado'
            ))

            # 2. Línea de Media Móvil (SMA)
            fig.add_trace(go.Scatter(
                x=df.index, 
                y=df['SMA_50'], 
                line=dict(color='orange', width=2), 
                name='Media Móvil (50 días)'
            ))

            fig.update_layout(height=600, template="plotly_dark")
            st.plotly_chart(fig, use_container_width=True)

            # --- DATOS CRUDOS ---
            with st.expander("Ver datos históricos crudos"):
                st.dataframe(df.sort_index(ascending=False))

    except Exception as e:
        st.error(f"Ocurrió un error: {e}")

else:
    st.info("👈 Ingresa un ticker (ej: XRO.AX, CSL.AX, BHP.AX) en el menú y presiona 'Analizar'.")