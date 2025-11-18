# 📈 Crypto Price Tracker

<div align="center">

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://crypto-price-tracker.streamlit.app/)
[![Hugging Face Spaces](https://img.shields.io/badge/🤗%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/ketsar/crypto-price-tracker)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.45.1-FF4B4B.svg)](https://streamlit.io)

**A real-time cryptocurrency price tracking dashboard built with Streamlit**

[Live Demo](https://crypto-price-tracker.streamlit.app/) • [HuggingFace Space](https://huggingface.co/spaces/ketsar/crypto-price-tracker) • [Report Bug](https://github.com/ketsar28/crypto-price-tracker/issues)

![App Screenshot](https://github.com/user-attachments/assets/21ade05d-00cd-4b18-b901-67c6f5b9fbc3)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#️-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Deployment](#-deployment)
- [Contributing](#-contributing)
- [Connect With Me](#-connect-with-me)
- [License](#-license)

---

## 🌟 Overview

**Crypto Price Tracker** is a real-time cryptocurrency monitoring dashboard that provides comprehensive market data for the top 100 cryptocurrencies. Built with Streamlit and powered by CoinMarketCap data, this application offers an intuitive interface for tracking crypto prices, market trends, and performance metrics across multiple timeframes and currencies.

### Why This Project?

- **Real-Time Data**: Stay updated with the latest cryptocurrency prices and market movements
- **Multi-Currency Support**: View prices in USD, IDR, BTC, and ETH
- **Interactive Visualizations**: Understand market trends through charts and graphs
- **Data Export**: Download filtered data for offline analysis
- **Responsive Design**: Clean, modern UI that works on all devices

---

## ✨ Features

### 📊 Core Features

- **Real-Time Price Tracking**
  - Fetches live data for top 100 cryptocurrencies from CoinMarketCap
  - Auto-refresh every 10 minutes with smart caching
  - Multi-currency support (USD, IDR, BTC, ETH)

- **Interactive Dashboard**
  - Filter by specific cryptocurrencies
  - Select number of top coins to display (1-100)
  - Sort data by price change performance
  - Customizable time periods (1h, 24h, 7d)

- **Key Metrics at a Glance**
  - Market cap, price, and volume data
  - Percentage changes across multiple timeframes
  - Quick-view metric cards for top selected coins

- **Rich Data Visualizations**
  - **Styled Data Table**: Conditional formatting with color-coded price changes
  - **Bar Chart**: Interactive visualization of percentage price changes
  - **Pie Chart**: Market capitalization distribution
  - **Gradient Coloring**: Visual representation of market cap rankings

- **Data Management**
  - Export filtered data to CSV format
  - Download complete dataset for offline analysis
  - Clean, formatted data ready for further processing

- **User-Friendly Interface**
  - Tabbed navigation for organized content
  - Sidebar controls for easy filtering
  - Responsive layout that adapts to screen size
  - Dark/Light mode support through Streamlit

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|-------------|
| **Framework** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) |
| **Language** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) |
| **Data Processing** | ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) |
| **Web Scraping** | ![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=flat) ![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-43B02A?style=flat) |
| **Visualization** | ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat) |
| **Deployment** | ![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Spaces-yellow) ![Streamlit Cloud](https://img.shields.io/badge/Streamlit-Cloud-FF4B4B) |

### Dependencies

```
streamlit==1.45.1
pandas==2.2.3
matplotlib==3.10.0
numpy==2.1.3
lxml==5.3.0
beautifulsoup4==4.12.3
requests==2.32.3
json5==0.9.25
Pillow==11.1.0
plotly==5.24.1
```

---

## 🚀 Installation

### Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/ketsar28/crypto-price-tracker.git
   cd crypto-price-tracker
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run master.py
   ```

5. **Access the app**
   - The application will automatically open in your default browser
   - Default URL: `http://localhost:8501`

---

## 💻 Usage

### Basic Usage

1. **Select Currency**: Choose your preferred currency from the sidebar (USD, IDR, BTC, ETH)
2. **Filter Cryptocurrencies**: Select specific coins you want to track
3. **Adjust Display**: Use the slider to set how many top coins to display
4. **View Data**: Navigate through different tabs:
   - **📊 Data Lengkap**: Complete data table with all metrics
   - **📈 Grafik Perubahan**: Price change visualization
   - **💰 Dominasi Pasar**: Market cap distribution

### Advanced Features

- **Sorting**: Enable sorting to rank coins by performance
- **Time Period**: Switch between 1h, 24h, and 7d price changes
- **Export Data**: Click the download button to save data as CSV

### Example Screenshots

#### Dashboard Overview
View real-time prices and market metrics at a glance.

#### Data Table
Detailed cryptocurrency data with conditional formatting.

#### Charts & Visualizations
Interactive charts showing price changes and market distribution.

---

## 📁 Project Structure

```
crypto-price-tracker/
│
├── master.py              # Main application file
├── requirements.txt       # Python dependencies
├── logo.jpg              # Application logo
├── cmc.json              # CoinMarketCap data cache
├── README.md             # Project documentation
│
└── .streamlit/           # Streamlit configuration (optional)
    └── config.toml       # App settings
```

### Key Files

- **master.py**: Core application logic, data fetching, and UI components
- **requirements.txt**: All Python package dependencies
- **logo.jpg**: Application logo displayed in sidebar
- **cmc.json**: Cached data from CoinMarketCap

---

## 🌐 Deployment

This application is deployed on multiple platforms:

### Streamlit Cloud
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://crypto-price-tracker.streamlit.app/)

Visit: [https://crypto-price-tracker.streamlit.app/](https://crypto-price-tracker.streamlit.app/)

### Hugging Face Spaces
[![Hugging Face Spaces](https://img.shields.io/badge/🤗%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/ketsar/crypto-price-tracker)

Visit: [https://huggingface.co/spaces/ketsar/crypto-price-tracker](https://huggingface.co/spaces/ketsar/crypto-price-tracker)

### Deploy Your Own

#### Deploy to Streamlit Cloud
1. Fork this repository
2. Sign up at [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Deploy from your forked repository

#### Deploy to Hugging Face Spaces
1. Create an account at [huggingface.co](https://huggingface.co)
2. Create a new Space with Streamlit SDK
3. Upload your files or connect to GitHub
4. Your app will be live in minutes!

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/ketsar28/crypto-price-tracker/issues).

### How to Contribute

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📱 Connect With Me

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-ketsar28-181717?style=for-the-badge&logo=github)](https://github.com/ketsar28/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-ketsarali-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/ketsarali/)
[![Instagram](https://img.shields.io/badge/Instagram-ketsar.aaw-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/ketsar.aaw/)

[![HuggingFace](https://img.shields.io/badge/🤗%20HuggingFace-ketsar-FFD21E?style=for-the-badge)](https://huggingface.co/ketsar)
[![Streamlit](https://img.shields.io/badge/Streamlit-ketsar28-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://share.streamlit.io/user/ketsar28)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-Contact%20Me-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://api.whatsapp.com/send/?phone=6285155343380&text=Hello!)

</div>

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Data provided by [CoinMarketCap](https://coinmarketcap.com/)
- Built with [Streamlit](https://streamlit.io/)
- Visualization powered by [Plotly](https://plotly.com/)
- Hosted on [Hugging Face Spaces](https://huggingface.co/spaces)

---

<div align="center">

**Made with ❤️ by [Ketsar Ali](https://github.com/ketsar28)**

**Copyright © 2025 Ketsar Ali. All rights reserved.**

⭐ If you find this project useful, please consider giving it a star!

</div>
