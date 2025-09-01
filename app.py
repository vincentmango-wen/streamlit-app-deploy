import streamlit as st  

st.title("サンプルアプリ②:少し複雑なWEBアプリ")

st.write("##### 動作モード1: 文字数カウント")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで文字数をカウントできます。")
st.write("##### 動作モード2: BMI値の計算")
st.write("身長と体重を入力することで、肥満度を表す体型指数のBMI値を算出できます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["文字数カウント", "BMI値の計算"]
)

st.divider()

if selected_item == "文字数カウント":
    input_message = st.text_input(label="文字数のカウント対象となるテキストを入力してください")
    text_count = len(input_message)
else:
    height = st.text_input(label="身長を入力してください(cm)")
    weight = st.text_input(label="体重を入力してください(kg)")
if st.button("実行"):
    st.divider()

    if selected_item == "文字数カウント":
        if input_message:
            st.write(f"入力されたテキストの文字数は{text_count}文字です")
        else:
            st.error("入力対象となるテキストを入力してから「実行ボタンを押してください」")
    else:
        if height and weight:
            try:
                bmi = round(int(weight) / ((int(height)/100) ** 2), 1)
                st.write(f"算出されたBMI値は{bmi}です")
            except ValueError:
                st.error("身長と体重は数値で入力してください。")
        else:
                st.error("身長と体重をどちらも入力してください")