import streamlit as st

# 1. アプリのタイトルと説明
st.title("石川家卵チェックアプリ")
st.write("Googleレンズでコピーした原材料の文字を、下の箱に貼り付けて「判定」を押してね。")

# 2. お父さんのNG材料リスト
ng_list = ['卵', 'たまご', '卵殻カルシウム', '液卵', '全卵', 'エッグパウダー', '粉末卵黄', '鶏卵', '魚卵', '乾燥卵', '全卵粉', '粉末卵', '乾燥卵白', '乾燥卵黄', '乾燥全卵', '液全卵', 'egg', 'エッグ', '玉子', 'マヨネーズ',
    'タマゴ', '鸡蛋', '계란', '달걀', 'œuf', 'huevo', 'Ei', 'uovo',
    '加糖卵黄', '加塩卵黄', '卵黄油', '卵殻粉', '卵白リゾチーム',
    'リゾチーム', '卵黄レシチン', 'レシチン', '卵加工品', '卵白ペプチド', '卵黄ペプチド',
    'うずら卵', 'カスタード', '卵殻','卵白','卵黄']

# 3. 入力ボックス（文字を貼り付ける場所）
copied_text = st.text_area("ここにコピーした文字を貼り付け", placeholder="原材料名：小麦粉、全卵、乳...")

# 4. 判定ボタンと処理
if st.button("判定スタート！"):
    if copied_text:
        danger_found = False
        detected = []

        # コピーされた文字の中にNGワードがあるかチェック
        for ng in ng_list:
            if ng in copied_text:
                detected.append(ng)
                danger_found = True

        if danger_found:
            # 警告メッセージを表示
            st.error("❌ ⚠️ 警告：ダメ！卵が含まれているよ！ ⚠️ ❌")
        else:
            st.success("⭕ 安全：確認ありがとう！大丈夫だよ！ ⭕")
    else:
        st.warning("文字を入力してください。")
