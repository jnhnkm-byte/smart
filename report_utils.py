"""논문용 리포트 생성 유틸리티"""

def show_report(text: str):
    """논문용 리포트를 표시하고 복사 가능하게 한다."""
    import streamlit as st
    st.markdown("### 📝 논문용 리포트")
    st.text_area("아래 텍스트를 복사하여 논문에 활용하세요:", text, height=300)


def fmt(val, decimals=3):
    """숫자 포맷팅"""
    if isinstance(val, (int, float)):
        return f"{val:.{decimals}f}"
    return str(val)
