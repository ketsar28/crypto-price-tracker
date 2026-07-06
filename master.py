# -*- coding: utf-8 -*-
"""
Created on Tue Sep 16 00:03:56 2025
@author: KETSAR - Improved by Antigravity (Google DeepMind)
"""
import streamlit as st
import pandas as pd
import requests
import json
from bs4 import BeautifulSoup
import plotly.express as px

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Crypto Tracker Pro - Real-Time Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Injeksi CSS Kustom untuk Tampilan Premium (Glassmorphism & Modern Typography) ---
st.markdown("""
    <style>
        /* Impor Font Google */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
        
        /* Set Font Global */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Styling Card untuk Metrik (Glassmorphism) */
        div[data-testid="stMetricValue"] {
            font-size: 1.8rem !important;
            font-weight: 700 !important;
            color: #ffffff !important;
        }
        div[data-testid="stMetricLabel"] {
            font-size: 0.9rem !important;
            font-weight: 500 !important;
            color: #a3a8b8 !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        div[data-testid="stMetricDelta"] {
            font-size: 0.9rem !important;
            font-weight: 600 !important;
        }
        
        /* Container untuk Card Kustom */
        .premium-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 18px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            transition: transform 0.2s, box-shadow 0.2s;
            margin-bottom: 12px;
        }
        .premium-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
            border-color: rgba(255, 255, 255, 0.2);
        }
        
        /* Styling Teks Kustom */
        .gainer-title {
            color: #00D084;
            font-weight: 700;
        }
        .loser-title {
            color: #FF4B4B;
            font-weight: 700;
        }
        
        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #0e1117;
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        /* Badge Status */
        .status-badge {
            background: linear-gradient(135deg, #00D084 0%, #00b371 100%);
            color: white;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            display: inline-block;
            margin-bottom: 15px;
        }
        
        /* Styling st.container(border=True) agar bergaya Glassmorphism */
        div[data-testid="stVerticalBlockBorder"] {
            background: rgba(255, 255, 255, 0.04) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            backdrop-filter: blur(10px) !important;
            padding: 18px !important;
        }
    </style>
""", unsafe_allow_html=True)

# --- Helper: Mengambil Kurs USD ke IDR ---
@st.cache_data(ttl=3600) # Cache exchange rate selama 1 jam
def get_usd_to_idr_rate():
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        res = requests.get(url, timeout=5)
        res.raise_for_status()
        data = res.json()
        return data.get('rates', {}).get('IDR', 16000.0)
    except Exception:
        # Fallback jika API Exchange Rate gagal
        return 16000.0

# --- Fungsi Pengambilan Data Utama ---
@st.cache_data(ttl=300) # Cache data kripto selama 5 menit
def load_data(currency_unit):
    # CoinMarketCap menyajikan USD, BTC, ETH di HTML awal. Jika IDR dipilih, kita scrape USD lalu konversi lokal
    cmc_currency = 'USD' if currency_unit == 'IDR' else currency_unit
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        cmc = requests.get('https://coinmarketcap.com', headers=headers, timeout=12)
        cmc.raise_for_status()
        soup = BeautifulSoup(cmc.content, 'html.parser')

        data_tag = soup.find('script', id='__NEXT_DATA__', type='application/json')
        if not data_tag:
            raise ValueError("Struktur halaman web target (CoinMarketCap) telah berubah.")
            
        coin_data = json.loads(data_tag.contents[0])
        
        # Ekstrasi data secara dinamis dari Next.js dehydrated query state
        queries = coin_data.get('props', {}).get('dehydratedState', {}).get('queries', [])
        listings = None
        for query in queries:
            query_key = query.get('queryKey', [])
            if isinstance(query_key, list) and 'homepage-data' in query_key:
                listings = query.get('state', {}).get('data', {}).get('data', {}).get('listing', {}).get('cryptoCurrencyList')
                if listings:
                    break
        
        # Fallback jika pencarian key dinamis gagal
        if not listings:
            try:
                listings = coin_data['props']['dehydratedState']['queries'][2]['state']['data']['data']['listing']['cryptoCurrencyList']
            except (KeyError, IndexError):
                pass
                
        if not listings:
            raise KeyError("Gagal memetakan data koin dari struktur JSON terbaru.")

        # Ambil kurs IDR jika diperlukan
        idr_rate = 1.0
        if currency_unit == 'IDR':
            idr_rate = get_usd_to_idr_rate()

        coin_name, coin_symbol, market_cap, price, volume_24h = [], [], [], [], []
        percent_change_1h, percent_change_24h, percent_change_7d = [], [], []

        for coin in listings:
            # Lewati index pasar/indeks buatan seperti 'CMC20' agar murni koin kripto
            if coin.get('symbol') == 'CMC20' or 'Index' in coin.get('name', ''):
                continue
                
            coin_name.append(coin['name'])
            coin_symbol.append(coin['symbol'])
            
            # Dapatkan data quotes
            quote_unit = next((quote for quote in coin['quotes'] if quote['name'] == cmc_currency), None)
            
            if quote_unit:
                raw_price = quote_unit.get('price')
                raw_market_cap = quote_unit.get('marketCap')
                raw_volume = quote_unit.get('volume24h')
                
                # Konversi ke IDR secara matematis jika user memilih IDR
                if currency_unit == 'IDR' and raw_price is not None:
                    price.append(raw_price * idr_rate)
                    market_cap.append(raw_market_cap * idr_rate if raw_market_cap is not None else None)
                    volume_24h.append(raw_volume * idr_rate if raw_volume is not None else None)
                else:
                    price.append(raw_price)
                    market_cap.append(raw_market_cap)
                    volume_24h.append(raw_volume)
                    
                percent_change_1h.append(quote_unit.get('percentChange1h'))
                percent_change_24h.append(quote_unit.get('percentChange24h'))
                percent_change_7d.append(quote_unit.get('percentChange7d'))
            else:
                price.append(None); market_cap.append(None); volume_24h.append(None)
                percent_change_1h.append(None); percent_change_24h.append(None); percent_change_7d.append(None)
        
        df = pd.DataFrame({
            'Nama Koin': coin_name, 'Simbol': coin_symbol,
            f'Kapitalisasi Pasar ({currency_unit})': market_cap, f'Harga ({currency_unit})': price,
            f'Volume 24j ({currency_unit})': volume_24h, 'Perubahan 1j (%)': percent_change_1h,
            'Perubahan 24j (%)': percent_change_24h, 'Perubahan 7h (%)': percent_change_7d
        })
        
        return df.dropna()
    except Exception as e:
        st.error(f"⚠️ **Error saat scraping:** {e}")
        return pd.DataFrame()

# --- Tampilan Header Modern ---
col_head_left, col_head_right = st.columns([3, 1])
with col_head_left:
    st.markdown('<div class="status-badge">🟢 Real-Time Data Active</div>', unsafe_allow_html=True)
    st.title('📈 Crypto Tracker Pro')
    st.markdown("Pantau pergerakan harga 100 aset kripto teratas secara langsung dari data agregasi global.")
with col_head_right:
    # Tampilkan kurs terkini di pojok kanan atas
    idr_rate_display = get_usd_to_idr_rate()
    st.markdown(
        f'<div class="premium-card" style="text-align: center; margin-top: 20px;">'
        f'<span style="font-size: 0.8rem; color:#a3a8b8;">KURS USD ➔ IDR</span><br>'
        f'<span style="font-size: 1.25rem; font-weight:700; color:#00D084;">Rp {idr_rate_display:,.2f}</span>'
        f'</div>',
        unsafe_allow_html=True
    )

st.divider()

# --- Sidebar Setup ---
with st.sidebar:
    st.image('logo.jpg', use_container_width=True)
    st.header('⚙️ Konfigurasi')
    currency_price_unit = st.selectbox('Pilih Mata Uang:', ('USD', 'IDR', 'BTC', 'ETH'))
    
    with st.spinner(f'Memuat data ({currency_price_unit})...'):
        df = load_data(currency_price_unit)
    
    if not df.empty:
        sorted_coin = sorted(df['Simbol'])
        # Tampilkan koin populer secara default
        default_selected = [c for c in ['BTC', 'ETH', 'SOL', 'BNB', 'ADA'] if c in sorted_coin]
        if not default_selected:
            default_selected = sorted_coin[:5]
            
        selected_coin = st.multiselect('Pilih Koin Kripto:', sorted_coin, default_selected)
        num_coin = st.slider('Tampilkan N Koin Teratas:', 1, 100, 12)
        percent_timeframe = st.selectbox('Periode Perubahan Harga:', ['24j', '1j', '7h'])
        sort_values = st.selectbox('Urutkan Berdasarkan Perubahan:', ['Tidak', 'Ya'])
    
    st.divider()
    with st.expander('ℹ️ Tentang Aplikasi'):
        st.markdown("""
        Aplikasi ini dioptimalkan dengan **Dynamic Next.js JSON Scraping Engine** dan **Exchange Rate API** untuk mendukung konversi multi-currency secara *real-time*.
        
        *   **Sumber Data:** CoinMarketCap
        *   **Konverter Kurs:** Open Exchange Rate API
        *   **Pengembang:** Ketsar (Tech Lead Upgrade)
        """)

# --- Konten Utama Dashboard ---
if not df.empty:
    # Filter data berdasarkan input sidebar
    df_selected_coin = df[df['Simbol'].isin(selected_coin)]
    df_coins = df_selected_coin[:num_coin]
    selected_percent_timeframe = f'Perubahan {percent_timeframe} (%)'

    # --- Bagian 1: Ringkasan Metrik Pasar & Insights ---
    st.subheader("⚡ Ringkasan Pasar Terpilih")
    cols = st.columns(min(len(df_coins), 4))
    for i, col in enumerate(cols):
        if i < len(df_coins):
            coin = df_coins.iloc[i]
            # Custom formatting berdasarkan currency
            if currency_price_unit == 'IDR':
                formatted_price = f"Rp {coin[f'Harga ({currency_price_unit})']:,.0f}"
            elif currency_price_unit in ['BTC', 'ETH']:
                formatted_price = f"{coin[f'Harga ({currency_price_unit})']:.6f} {currency_price_unit}"
            else:
                formatted_price = f"${coin[f'Harga ({currency_price_unit})']:,.2f}"
                
            col.metric(
                label=f"{coin['Nama Koin']} ({coin['Simbol']})",
                value=formatted_price,
                delta=f"{coin['Perubahan 24j (%)']:.2f}% (24j)"
            )
    
    st.divider()

    # --- Bagian 2: Top Gainers & Losers & Market Dominance (3 Kolom Premium) ---
    col_gainer, col_loser, col_converter = st.columns([1, 1, 1])
    
    with col_gainer:
        st.markdown('<h3 class="gainer-title">🔥 Top 3 Gainers (24j)</h3>', unsafe_allow_html=True)
        # Urutkan berdasarkan persentase kenaikan 24j terkecil ke terbesar
        top_gainers = df.sort_values(by='Perubahan 24j (%)', ascending=False).head(3)
        for _, g_coin in top_gainers.iterrows():
            p_val = g_coin[f'Harga ({currency_price_unit})']
            price_str = f"Rp {p_val:,.0f}" if currency_price_unit == 'IDR' else (f"${p_val:,.2f}" if currency_price_unit == 'USD' else f"{p_val:.6f}")
            st.markdown(
                f'<div class="premium-card">'
                f'<strong>{g_coin["Nama Koin"]} ({g_coin["Simbol"]})</strong><br>'
                f'<span style="font-size: 1.1rem; font-weight:600;">{price_str}</span> '
                f'<span style="color:#00D084; font-weight:bold; margin-left:10px;">+{g_coin["Perubahan 24j (%)"]:.2f}%</span>'
                f'</div>',
                unsafe_allow_html=True
            )

    with col_loser:
        st.markdown('<h3 class="loser-title">❄️ Top 3 Losers (24j)</h3>', unsafe_allow_html=True)
        top_losers = df.sort_values(by='Perubahan 24j (%)', ascending=True).head(3)
        for _, l_coin in top_losers.iterrows():
            p_val = l_coin[f'Harga ({currency_price_unit})']
            price_str = f"Rp {p_val:,.0f}" if currency_price_unit == 'IDR' else (f"${p_val:,.2f}" if currency_price_unit == 'USD' else f"{p_val:.6f}")
            st.markdown(
                f'<div class="premium-card">'
                f'<strong>{l_coin["Nama Koin"]} ({l_coin["Simbol"]})</strong><br>'
                f'<span style="font-size: 1.1rem; font-weight:600;">{price_str}</span> '
                f'<span style="color:#FF4B4B; font-weight:bold; margin-left:10px;">{l_coin["Perubahan 24j (%)"]:.2f}%</span>'
                f'</div>',
                unsafe_allow_html=True
            )

    with col_converter:
        st.markdown('<h3>🧮 Kalkulator Konverter</h3>', unsafe_allow_html=True)
        with st.container():
            calc_coin_symbol = st.selectbox("Pilih Kripto Asal:", df['Simbol'].tolist(), index=0, key="calc_coin")
            calc_amount = st.number_input("Jumlah Koin:", min_value=0.0, value=1.0, step=0.1, key="calc_amt")
            
            # Hitung konversi
            selected_coin_data = df[df['Simbol'] == calc_coin_symbol].iloc[0]
            coin_price_in_selected = selected_coin_data[f'Harga ({currency_price_unit})']
            total_value = calc_amount * coin_price_in_selected
            
            # Tampilkan hasil
            if currency_price_unit == 'IDR':
                result_str = f"Rp {total_value:,.2f}"
            elif currency_price_unit == 'USD':
                result_str = f"${total_value:,.2f}"
            else:
                result_str = f"{total_value:,.6f} {currency_price_unit}"
                
            st.markdown(
                f'<div style="margin-top:15px; padding:10px; background:rgba(0,208,132,0.1); border-radius:8px; text-align:center;">'
                f'<span style="font-size: 0.8rem; color:#a3a8b8;">ESTIMASI NILAI ({currency_price_unit})</span><br>'
                f'<span style="font-size: 1.3rem; font-weight:700; color:#ffffff;">{result_str}</span>'
                f'</div>',
                unsafe_allow_html=True
            )

    st.divider()

    # --- Bagian 3: Tabs Utama Dashboard ---
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Data Lengkap Pasar", 
        "🗺️ Heatmap Kripto (Treemap)", 
        "📈 Grafik Perubahan Harga",
        "💰 Dominasi Pasar"
    ])

    with tab1:
        st.subheader('Tabel Data Harga Kripto (Real-Time)')
        
        def style_dataframe(df_to_style, currency_unit):
            def color_change(val):
                if pd.isna(val): return ''
                color = '#ff4b4b' if val < 0 else '#00D084'
                return f'color: {color}'

            format_dict = {
                f'Harga ({currency_unit})': '{:,.2f}' if currency_unit in ['USD', 'IDR'] else '{:,.6f}', 
                f'Kapitalisasi Pasar ({currency_unit})': '{:,.0f}',
                f'Volume 24j ({currency_unit})': '{:,.0f}', 
                'Perubahan 1j (%)': '{:+.2f}%',
                'Perubahan 24j (%)': '{:+.2f}%', 
                'Perubahan 7h (%)': '{:+.2f}%'
            }
            change_cols = ['Perubahan 1j (%)', 'Perubahan 24j (%)', 'Perubahan 7h (%)']
            
            styled_df = df_to_style.style.format(format_dict).apply(
                lambda x: [color_change(v) for v in x], subset=change_cols
            ).background_gradient(
                cmap='Blues', subset=[f'Kapitalisasi Pasar ({currency_unit})']
            )
            return styled_df
            
        if sort_values == 'Ya':
            df_coins_sorted = df_coins.sort_values(by=selected_percent_timeframe, ascending=False)
        else:
            df_coins_sorted = df_coins
        
        st.dataframe(style_dataframe(df_coins_sorted, currency_price_unit), use_container_width=True, hide_index=True)

        # Tombol Download CSV
        @st.cache_data
        def to_csv(df_to_convert):
            return df_to_convert.to_csv(index=False).encode('utf-8')

        csv_data = to_csv(df_selected_coin)
        st.download_button(
            label="📥 Download Data Lengkap (CSV)", 
            data=csv_data,
            file_name=f'crypto_data_{currency_price_unit.lower()}.csv', 
            mime='text/csv'
        )

    with tab2:
        st.subheader("🗺️ Heatmap Pasar Kripto (Berdasarkan Kapitalisasi Pasar)")
        st.write("Heatmap ini menyajikan visualisasi ukuran kapitalisasi pasar kripto (luas kotak) dan kinerja harganya (warna kotak). Hijau tua melambangkan kenaikan kuat, merah tua melambangkan koreksi tajam.")
        
        # Siapkan data untuk Treemap (kita gunakan Top 30 koin dari sidebar pilihan agar seimbang)
        treemap_df = df_coins.copy()
        
        # Buat kolom label kustom untuk plot
        treemap_df['Label'] = treemap_df['Simbol'] + "<br>" + treemap_df[f'Harga ({currency_price_unit})'].apply(
            lambda x: f"Rp {x:,.0f}" if currency_price_unit == 'IDR' else (f"${x:,.2f}" if currency_price_unit == 'USD' else f"{x:.5f}")
        ) + "<br>" + treemap_df['Perubahan 24j (%)'].apply(lambda x: f"{x:+.2f}%")
        
        fig_tree = px.treemap(
            treemap_df,
            path=['Simbol'],
            values=f'Kapitalisasi Pasar ({currency_price_unit})',
            color='Perubahan 24j (%)',
            hover_data=[f'Harga ({currency_price_unit})', 'Perubahan 24j (%)'],
            color_continuous_scale=[
                [0.0, '#b2182b'], # Merah pekat untuk koreksi dalam
                [0.5, '#f7f7f7'], # Abu-abu/Putih untuk netral (0%)
                [1.0, '#1a9850']  # Hijau pekat untuk lonjakan kuat
            ],
            color_continuous_midpoint=0,
            custom_data=['Label']
        )
        
        fig_tree.update_traces(
            texttemplate="%{customdata[0]}",
            textposition="middle center",
            hovertemplate="<b>%{label}</b><br>Market Cap: %{value:,.0f}<br>Perubahan 24j: %{color:.2f}%"
        )
        fig_tree.update_layout(
            margin=dict(t=10, l=10, r=10, b=10),
            height=500
        )
        st.plotly_chart(fig_tree, use_container_width=True)

    with tab3:
        st.subheader(f'Grafik Perubahan Harga (%) - Periode {percent_timeframe}')
        
        df_plot = df_coins[['Simbol', selected_percent_timeframe]].set_index('Simbol').copy()

        df_plot['Naik'] = df_plot[selected_percent_timeframe].where(df_plot[selected_percent_timeframe] > 0, 0)
        df_plot['Turun'] = df_plot[selected_percent_timeframe].where(df_plot[selected_percent_timeframe] < 0, 0)
        
        if sort_values == 'Ya':
            df_plot = df_plot.sort_values(by=selected_percent_timeframe)
            
        st.bar_chart(
            df_plot[['Naik', 'Turun']],
            color=['#00D084', '#FF4B4B']
        )

    with tab4:
        st.subheader('Distribusi Kapitalisasi Pasar')
        market_cap_col = f'Kapitalisasi Pasar ({currency_price_unit})'
        pie_df = df_coins[['Simbol', market_cap_col]].copy()
        pie_df[market_cap_col] = pd.to_numeric(pie_df[market_cap_col])

        fig = px.pie(
            pie_df, 
            values=market_cap_col, 
            names='Simbol',
            title='Dominasi Pasar Koin Pilihan', 
            hole=.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(
            margin=dict(t=40, l=10, r=10, b=10),
            legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)

else:
    st.error("❌ **Gagal memuat data pasar.**")
    st.info("💡 **Solusi Pemecahan Masalah:**\n"
            "1. Periksa koneksi internet Anda.\n"
            "2. CoinMarketCap mungkin sedang membatasi akses (Rate Limit) untuk sementara waktu. Coba segarkan halaman dalam 1-2 menit.\n"
            "3. Jika dideploy di Streamlit Cloud, Anda bisa mencoba tombol 'Reboot App' dari menu pojok kanan atas.")