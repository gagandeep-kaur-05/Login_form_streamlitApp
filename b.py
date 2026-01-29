import streamlit as st

#header
st.header("Students Record Management")

#Title of the app
st.title("Student CRUD Application")

#subheader
st.subheader("Manage student records efficiently and effectively")

#text
st.text("This is an application to manage student records")

#horizontal line using markdown
st.markdown("---------")
#to format text
st.markdown("**Bold Text**")
st.markdown("*Italic Text*")
st.markdown("- Item 1\n- Item 2")
st.markdown("<h3 style='color:red'>Red Text</h3>", unsafe_allow_html=True)

#write method- most flexible function(text, numbers, lists, dicts, dataframes)
st.write("Welcome!!!")
st.write({"name":"Gagan", "role":"Student"})
st.write([1,2,3])

#caption method
st.caption("This is a caption for the student management system")

#code method to display code snippets
st.code("""
def add(a,b):
    return a +b
""", language="python")

#latex method to display mathematical equations
st.latex(r'''
a^2 + b^2 = c^2
''')

#divider method- visual horizontal line separator
st.divider()

#button
if st.button("Click Me"):
    st.write("button clicked!")
    st.success("Operation successful")
    st.snow()
else:
    st.write("Button not clicked yet")
    st.error("Connection error!")

#input method to take input from user
name=st.text_input("Enter your name")
if name=="":
    st.warning("Name can't be empty")
elif not name.isalpha():
    st.error("Invalid input")
else:
    st.write(f"Hello {name}!")

#age=st.text_input("Enter age")
#if age!=int(age):
    #st.error("Enter valid age")

#text area
feedback=st.text_area("Enter feedback")
st.write(feedback)

#checkbox creation
if st.checkbox("I agree to the terms n conditions"):
    st.write("Thanks!")

#radio buttons
gender= st.radio("Select ur gender:",("Male","Female","Other"))
st.write("You selected ",gender)

#selectbox method for dropdown
country= st.selectbox("Select ur country: ",("India","Dubai","Pak"))
st.write("You are from ", country)

#select multiple options
skills= st.multiselect(
    "Select skills:", ["Python","SQL","ML","Streamlit"]
)
st.write("You selected:",skills)

#slider method to create a slider
age= st.slider("Select your age:", 0,100,25)
st.write(f"you are {age} years old")
st.divider()

#file uploader
uploaded_file= st.file_uploader("Choose a file")
if uploaded_file is not None:
    st.success("file uploaded successfully")
    st.write(f"Filename: {uploaded_file.name}")
st.divider()

#form method
with st.form("my_form"):
    name= st.text_input("Name")
    age=st.number_input("Age",0,100)
    submit= st.form_submit_button("Submit")

if submit:
    st.write(name,age)
st.divider()

with st.form("login"):
    user= st.text_input("Username")
    pwd=st.text_input("Password",type="password")
    login= st.form_submit_button("Login")

if login:
    st.success("Login Successful")

st.divider()
#columns method to create columns
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.write("This is column 1")
with col2:
    st.header("Column 2")
    st.write("This is column 2")
with col3:
    st.header("Column 3")
    st.write("This is column 3")
st.divider()

#container method
container= st.container()
container.write("Inside the container")
container.button("Click me")
st.divider()

data = {
    'Name': ['Anurag', 'Sumit', 'Rohit'],
    'Age': [21, 22, 20],
    'Course': ['B.Tech', 'M.Tech', 'BBA']
}
st.table(data)
st.divider()

#sidebar method to
st.sidebar.title("Menu")
option = st.sidebar.selectbox(
"Choose page",
["Home", "About", "Contact"]
)
st.sidebar.write(f"You selected: {option}")

#cache data
@st.cache_data
def load_data():
    return [1,2,3,4]
data= load_data()
st.write(data)