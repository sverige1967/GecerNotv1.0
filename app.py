
import streamlit as st

st.set_page_config(
    page_title="GeçerNot v.1.0",
    page_icon="🎓"
)

st.title("🎓 GeçerNot v.1.0")
st.subheader("Liseliler için not hesaplama uygulaması")

st.write("İkinci yazılıdan kaç almanız gerektiğini hesaplayın.")

ders = st.text_input("Dersin adını giriniz:")

ilk_not = st.number_input(
    "İlk yazılı notunuzu giriniz:",
    min_value=0,
    max_value=100,
    step=1
)

if st.button("Hesapla"):
    if ders.strip() == "":
        st.warning("Lütfen dersin adını giriniz.")
    else:
        gereken_not = 100 - ilk_not

        st.subheader("Sonuç")

        if gereken_not <= 0:
            st.success(f"{ders} dersi için ilk notunuz yeterli.")
        else:
            st.info(
                f"{ders} dersinden ikinci yazılıda "
                f"en az {gereken_not} almalısınız."
            )

st.divider()

st.caption("GeçerNot v.1.0 | Liseliler için geliştirilmiştir.")
st.caption("Geliştirici: sverige1967")
st.caption("GitHub: github.com/sverige1967")
