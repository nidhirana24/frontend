import streamlit as st


#Page setup 
st.set_page_config(page_title="State management",layout="centered")
st.title("Streamlit state management mastery")

st.markdown("""
Master how Streamlit keeps track of values and interactions  
even though the app script *reruns* every time you touch a widget.  
Below are three hands-on exercises — all powered by `st.session_state`.
""")

#Tabs for organization
tab1,tab2,tab3=st.tabs(["Counter App","Multi-step Form", "Linked widgets"])

#-----------Tab 1-------------
with tab1:
    st.subheader("Persistent Counter")
    #Initialize counter if not yet present 
    if "count" not in st.session_state:
        st.session_state.count=0

    #Display current count
    st.write(f"Current count: **{st.session_state.count}**")
    #or use st.metric(label="Current count",value=st.session_state.count)

    #Increment button
    col1,col2=st.columns(2)
    with col1:
        if st.button("Count Up"):
            st.session_state.count+=1
            st.write("Count incremented")
    with col2:
        #Reset button
        if st.button("Reset"):
            st.session_state.count=0
            st.write("Counter reset")
    st.info("Try clicking the button multiple times. The counter value persists because of st.session_state")

#------------Tab 2--------------
with tab2:
    st.subheader("Multi-step form")

    #Initialize steps
    if "step" not in st.session_state:
        st.session_state.step=1

    #Step 1:Name
    if st.session_state.step==1:
        with st.form("Name_form"):
            name=st.text_input("Enter your name")
            submitted=st.form_submit_button("Next")
            if submitted:
                if name.strip():
                    st.session_state.name=name
                    st.session_state.step=2
                else:
                    st.warning("Please enter your name before proceeding")

    #Step 2: Age
    if st.session_state.step==2:
        with st.form("Age_form"):
            age=st.number_input("Enter your age: ")
            col1,col2=st.columns(2)
            with col1:
                back=st.form_submit_button("Back")
            with col2:
                submit=st.form_submit_button("Submit")
            
            if back:
                st.session_state.step=1
            elif submit:
                st.session_state.age=age
                st.session_state.step=3

    elif st.session_state.step==3:
        st.success(f"Hello **{st.session_state.name}**, age **{st.session_state.age}**")
        if st.button("Start Over"):
            st.session_state.step=1

    st.caption("Forms run only when you hit *Submit*, preventing unwanted script reruns.")
    
