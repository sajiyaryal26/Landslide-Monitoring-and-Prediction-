import streamlit as st
st.markdown("""
<style>
    .hero {
        height : 30vh;
        background-image : url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQnx8KgI9P7Gbu-bdgHXf86TsEsDINE_3iezkgPI4gjFBoKgyLKaS9aKHo&s=10");
        background-size : cover;
        background-position: center;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding-left: 10px;
        gap : 0px;

    }
    .hero h1 {
        color: white;
        padding: 0;
        font-size: 25px;
        line-height: 1.8;
    }

.hero p {
    color: white;
    font-size: 15px;
    padding: 0;
    line-height: 1.8;
}
</style>
<div class = "hero">
    <h1> Welcome To </h1>
    <h1> Landslide Monitor App </h1>
    <p> Track, explore and report landslide information across Nepal </p> 
</div>
""", unsafe_allow_html = True)
col1,col2,col3 = st.columns(3)
with col1:
    st.markdown(":blue[📋 120]")
    st.write("**Total Report**")
with col2:
    st.markdown(":green[✅85]")
    st.write("**Verified**")
with col3:
    st.markdown(":yellow[⌛35]")
    st.write("**Pending**")

data = {
    "ID" : ["LS120" , "LS119" , "LS118" , "LS117" , "LS116"],
    "LOCATION" : ["Sindhupalchowk", "Mustang" , "Myagdi" , "Dolakha" , "Rasuwa"],
    "SEVIRITY" : ["🔴High" , "🟡Low" , "🟠Medium","🟡Low", "🟠Medium"],
    "STATUS" : ["✅Verified", "⌛Pending" , "✅Verified" , "✅Verified", "⌛Pending"]
}
st.dataframe(data)