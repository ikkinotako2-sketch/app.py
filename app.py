mkdir -p note_ai_assistant
cd note_ai_assistant
streamlit
pandas
plotly
requests
Pillow
openai  # または groq, anthropic などお好みで
pip install -r requirements.txt
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="AI Note Studio", layout="wide", initial_sidebar_state="expanded")

# サイドバー
st.sidebar.title("🌌 AI Note Studio")
st.sidebar.markdown("**没入型 note 記事生成 & 分析**")
page = st.sidebar.radio("メニュー", ["記事生成", "作家分析", "人気傾向", "設定"])

# ====================== 記事生成 ======================
if page == "記事生成":
    st.title("✍️ 没入型 note 記事生成")
    st.markdown("**キーワードだけで、3Dカメラワークのような深みのある文章を自動生成**")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        topic = st.text_input("トピックを入力してください", "現役大学生の副業", key="topic")
    
    with col2:
        if st.button("🚀 記事を生成", type="primary", use_container_width=True):
            with st.spinner("没入感のある物語を紡いでいます..."):
                # ここに実際のLLM呼び出しを入れる（仮のサンプル）
                st.success("生成完了！")
                st.markdown("### 生成記事プレビュー")
                
                st.markdown(f"""
                ### {topic} - 僕が大学で学んだリアル

                夜の研究室。窓の外に広がる街の灯りを背に、僕はキーボードを叩いていた。  
                視点がゆっくりパンして、過去の自分にフォーカスする——。
                
                初めての副業で全然稼げず落ち込んだあの夜から、今月8万円を突破した今日まで。  
                失敗談も含めて、本音で語ります。
                """)
                
                st.image("https://picsum.photos/id/1015/800/400", caption="生成画像例")
    
    # 修正エリア
    if "generated" in st.session_state:
        correction = st.text_area("修正指示を入力（例: 失敗談をもっと詳しく）")
        if st.button("修正して再生成"):
            st.info("修正を適用して再生成中...")

# ====================== 作家分析 ======================
elif page == "作家分析":
    st.title("📊 note 作家分析ダッシュボード")
    username = st.text_input("noteユーザー名を入力（例: @example_user）", "")
    
    if st.button("分析開始", type="primary"):
        with st.spinner("データを取得・可視化中..."):
            # 仮データ
            data = {
                "記事タイトル": ["副業1年目", "noteで月10万", "失敗から学んだこと"],
                "スキ数": [245, 892, 156],
                "閲覧数": [12400, 45200, 8700]
            }
            df = pd.DataFrame(data)
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("総スキ", "1,293")
                st.metric("総閲覧", "66,300")
            with col2:
                st.metric("フォロワー", "2,847")
            
            fig = px.bar(df, x="記事タイトル", y=["スキ数", "閲覧数"], title="記事別パフォーマンス", barmode="group")
            st.plotly_chart(fig, use_container_width=True)

# ====================== 人気傾向 ======================
elif page == "人気傾向":
    st.title("🔥 note 人気傾向（自動更新）")
    st.info(f"最終更新: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    st.markdown("**現在のトレンド**: 副業体験談 × リアル失敗談 × AI活用")

# ====================== 設定 ======================
else:
    st.title("設定")
    st.markdown("APIキーやnote投稿設定などはここで")

st.caption("AI Note Studio - 没入感を追求した note クリエイター支援ツール")
