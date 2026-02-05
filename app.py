"""
PSX Trader - Streamlit Dashboard

A modern web interface for the PSX Trading Agent.
Run with: streamlit run app.py
"""

import streamlit as st
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

# Page configuration
st.set_page_config(
    page_title="PSX Trader",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
    }
    .stMetric {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
    }
    .signal-approved {
        color: #28a745;
        font-weight: bold;
    }
    .signal-rejected {
        color: #dc3545;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """Main application entry point."""
    
    # Sidebar navigation
    st.sidebar.markdown("# 📈 PSX Trader")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Navigation",
        ["🏠 Dashboard", "📊 Signals", "📈 Backtest", "💼 Positions", "⚙️ Settings"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Quick Actions")
    
    if st.sidebar.button("🔄 Update Data", use_container_width=True):
        with st.spinner("Updating price data..."):
            try:
                from src.agents.data_agent import DataAgent
                agent = DataAgent()
                results = agent.update_all_prices(lookback_days=30)
                agent.cleanup()
                st.sidebar.success(f"Updated {len(results)} tickers")
            except Exception as e:
                st.sidebar.error(f"Error: {e}")
    
    if st.sidebar.button("🚀 Generate Signals", use_container_width=True):
        st.sidebar.info("Run `python run_daily.py` from terminal")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("*PSX Trading Agent v1.0*")
    
    # Route to appropriate page
    if page == "🏠 Dashboard":
        from pages.dashboard import render
        render()
    elif page == "📊 Signals":
        from pages.signals import render
        render()
    elif page == "📈 Backtest":
        from pages.backtest import render
        render()
    elif page == "💼 Positions":
        from pages.positions import render
        render()
    elif page == "⚙️ Settings":
        from pages.settings import render
        render()


if __name__ == "__main__":
    main()
