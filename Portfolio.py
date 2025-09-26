import streamlit as st
import info
import pandas as pd
st.header("About Me")
st.image(info.profile_picture, width=200)
st.write(info.about_me)

st.sidebar.header("Links")
st.sidebar.markdown(f"[LinkedIn]({info.my_linkedin_url})")
st.sidebar.markdown(f"[GitHub]({info.my_github_url})")
st.sidebar.markdown(f"[Email Me](mailto:{info.my_email_address})")

st.header("Education")
edu = info.education_data
st.subheader(edu["Institution"])
st.write(edu["Degree"])
st.write("Graduation:", edu["Graduation Date"], " | GPA:", edu["GPA"])
st.dataframe(pd.DataFrame(info.course_data), hide_index=True)


st.header("Experience")
for job, (bullets, img) in info.experience_data.items():
    with st.expander(job):
        st.image(img, width=250)
        for b in bullets:
            st.write(f"- {b}")

            
st.header("Projects")
for name, details in info.projects_data.items():
    with st.expander(name):
        if isinstance(details, (list, tuple)):
            for line in details:
                st.write(f"- {line}")
        else:
            st.write(str(details))

            
st.header("Skills")
for lang, pct in info.programming_data.items():
    st.write(f"**{lang}**")
    st.progress(int(pct))
    

    
st.header("Activities")

for title, (bullets, img) in info.leadership_data.items():
    st.subheader(title)
    for b in bullets:
        st.write(f"-- {b}")
    if img: 
        st.image(img, width=250)

for title, (bullets, img) in info.activity_data.items():
    st.subheader(title)
    for b in bullets:
        st.write(f"-- {b}")
    if img:
        st.image(img, width=250)
