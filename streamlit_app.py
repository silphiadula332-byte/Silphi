import streamlit as st

st.title("Silphi - IA na yo")

q = st.text_input("Yo : Loba na Silphi").lower()

if q:
    if "mbote" in q:
        st.write("Silphi : Oui mbote, boni sante ?")
        st.write("Silphi : Libota boni ?")
    elif "malamu" in q:
        st.write("Silphi : Nga pe naza malamu, Jah azo sunga")
        st.write("Silphi : Olingi nasunga yo po oyeba benefice ?")
    elif q == "nakei":
        st.write("Silphi : Kende malamu")
    elif q == "oui":
        st.write("Silphi : O sombaki na combien ? Oteki na combien ?")
    elif "non" in q:
        st.write("Silphi : Ok, na comprendre")
    elif "prix" in q:
        st.write("Silphi : O sombaki na combien ? Olingi gagner combien ?")
    else:
        st.write("Silphi : Mot oyo nayebi te")
