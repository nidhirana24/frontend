import streamlit as st

#Page config
st.set_page_config(page_title="Layout + Widgets",page_icon="🧱",layout="wide")

#Sidebar Section
st.sidebar.title("Controls Panel")
st.sidebar.markdown("Use these controls to customize the main page: ")

#Sidebar widgets
username= st.sidebar.text_input("Enter your name: ")
theme_choice=st.sidebar.selectbox("Choose Theme: ",["Light","Dark","Colourful"])
show_extra=st.sidebar.checkbox("Show extra info")
page_choice = st.sidebar.radio("Select section: ",["Layout Demo","Input Widget Showcase"])

st.sidebar.markdown("---")
st.sidebar.write("Streamlit Demo App")

#Title and header
st.title("My first Streamlit App")
st.markdown(f"Welcome, **{username or 'Guest'}** to my static page !")

#Page 1 : Layout Demo
if page_choice=="Layout Demo":
    st.header("Layout Demo")
    #Columns Layout
    col1,col2,col3=st.columns(3)

    with col1:
        st.header("Column 1")
        st.write("You can use this for **data stats**,**KPIs**,or small text blocks.")

    with col2:
        st.header("Column 2")
        st.markdown("Use this space for charts,plots or progress bars")
        progress=st.progress(65)

    with col3:
        st.header("Column 3")
        st.write("Ideal for summaries, insights or buttons.")
        st.button("Click Me!")

    #Expander section
    with st.expander("Learn more about this layout"):
        st.markdown("""
    **Expander** allows you to hide extra content until the user clicks to open it.

    - Useful for FAQs, details, or long explainations.
    - Keeps the main UI clean.
    - You can include markdown, images, or even charts inside.
                    
    Example usage:
    ```python
    with st.expander("See Details"):
        st.write("Hidden text appears here.")
    """)
    #Instead of this ``` template usage , we can use st.code("""with st.expander("See Details"): st.write("Hidden text appears here.")""",language="python")
    
    #Conditional Content based on Sidebar Checkbox
    if show_extra:
        with st.container():
            st.subheader("Extra Info Section")
            st.info("This block appears because you enabled 'Show extra info' in the sidebar")
            st.markdown("You can wrap grouped content inside `st.container()` for better organization.")
    #Markdown and text content 
    st.markdown("""
    ###About this page
                
    This is a simple static Streamlit page created for learning **basic UI components**

    ###Features:
    - Clean, minimal layout
    - Uses markdown for formatting
    - Perfect starting point for your app 
                
    You can use **bold text** , *italics*, or even add `inline code` easily.
                
    **Made with love using Streamlit**
    """)

#Page 2: Input Widgets Showcase
elif page_choice=="Input Widgets Showcase":
    st.header("Input widgets showcase")
    st.markdown("""
Explore how **Streamlit Widgets** capture and display user input instantly.
Each interaction updates the page dynamically - no manual refresh needed.
""")
    
#Text input
st.subheader("Text Input")
user_name=st.text_input("Enter your name: ")
if user_name:
    st.success(f"Hello, **{user_name}**! Welcome to the widget demo.")
else:
    st.info("Please type your name above.")

st.markdown("---")

#Checkbox
st.subheader("Checkbox")
subscribe= st.checkbox("Subscribe to updates")
if subscribe:
    st.write("You've subscribed to updates - thankyou")
else:
    st.write("You're not subscribed yet.")

st.markdown("---")

#Buttons
st.subheader("Button")
if st.button("Click me!"):
    st.balloons()
    st.success("Button clicked!")
else:
    st.write("Press the button to trigger an action.")

st.markdown("---")
st.caption("Tip: Every widget call in streamlit stores its own state automatically- no backend logic needed")
#Simple write example
st.write("Streamlit makes building web apps with Python super simple! ")
