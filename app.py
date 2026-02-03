# import streamlit as st
# import joblib
# import numpy as np

# # Load trained model
# model = joblib.load('regression_model.joblib')

# st.title("Job Package Prediction based on CGPA")
# st.write("Enter your CGPA to predict the expected job package:")

# cgpa = st.number_input(
#     "CGPA",
#     min_value=0.0,
#     max_value=10.0,
#     step=0.1
# )

# if st.button("Predict Package"):
#     input_data = np.array([[cgpa]])
#     prediction = model.predict(input_data)
    
#     predicted_value = prediction.item()
#     predicted_value = max(predicted_value, 0)  # avoid negative package
    
#     st.success(f"Predicted Package: {predicted_value:.2f} LPA")




# import streamlit as st
# import joblib
# import numpy as np
# import time

# # Page configuration
# st.set_page_config(
#     page_title="Job Package Predictor",
#     page_icon="🎓",
#     layout="centered"
# )

# # Load model
# model = joblib.load('regression_model.joblib')

# # Title section
# st.markdown(
#     "<h1 style='text-align: center;'>🎓 Job Package Prediction</h1>",
#     unsafe_allow_html=True
# )
# st.markdown(
#     "<p style='text-align: center;'>Predict your expected job package based on CGPA</p>",
#     unsafe_allow_html=True
# )

# st.divider()

# # Sidebar
# st.sidebar.header("📌 Instructions")
# st.sidebar.write(
#     """
#     • Enter your CGPA  
#     • Click **Predict Package**  
#     • View your estimated salary  
#     """
# )

# # CGPA input (slider = more interactive)
# cgpa = st.slider(
#     "📊 Select your CGPA",
#     min_value=0.0,
#     max_value=10.0,
#     step=0.1
# )

# # Button
# if st.button("🚀 Predict Package"):
    
#     # Progress bar animation
#     progress = st.progress(0)
#     for i in range(100):
#         time.sleep(0.01)
#         progress.progress(i + 1)

#     # Prediction
#     input_data = np.array([[cgpa]])
#     prediction = model.predict(input_data)
#     predicted_value = max(prediction.item(), 0)

#     st.divider()

#     # Result display
#     st.success("✅ Prediction Successful!")

#     st.metric(
#         label="💼 Expected Job Package",
#         value=f"{predicted_value:.2f} LPA"
#     )

#     st.info("📌 *This prediction is based on historical data and may vary in real scenarios.*")

# st.divider()

# st.caption("📘 Mini Project | Machine Learning | Streamlit App")


import streamlit as st
import joblib
import numpy as np
import matplotlib.pyplot as plt
import time

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Job Package Predictor",
    page_icon="🎓",
    layout="centered"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(to right, #e0f7fa, #fce4ec);
}
h1 {
    color: #2c3e50;
}
.stButton>button {
    background-color: #6a1b9a;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}
.stButton>button:hover {
    background-color: #4a148c;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Load Model ----------------
model = joblib.load('regression_model.joblib')

# ---------------- Title ----------------
st.markdown("<h1 style='text-align:center;'>🎓 Job Package Prediction System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Predict your job package using academic & skill details</p>", unsafe_allow_html=True)

st.divider()

# ---------------- Sidebar ----------------
st.sidebar.header("📌 Student Details")
st.sidebar.write("Fill all inputs for better prediction")

# ---------------- Inputs (OPTION 4) ----------------
cgpa = st.slider("📊 CGPA", 0.0, 10.0, 7.0, 0.1)
internships = st.number_input("💼 Number of Internships", 0, 10, 1)
projects = st.number_input("📂 Number of Projects", 0, 20, 2)
skills = st.number_input("🛠️ Number of Technical Skills", 0, 30, 5)

# ---------------- Predict Button ----------------
if st.button("🚀 Predict Package"):

    # Progress animation
    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    # Prepare input (adjust if your model supports multiple features)
    input_data = np.array([[cgpa, internships, projects, skills]])

    prediction = model.predict(input_data)
    predicted_value = max(prediction.item(), 0)

    st.divider()
    st.success("✅ Prediction Successful!")

    st.metric(
        label="💼 Expected Job Package",
        value=f"{predicted_value:.2f} LPA"
    )

    # ---------------- Graph (OPTION 1) ----------------
    st.subheader("📈 CGPA vs Predicted Package")

    cgpa_range = np.linspace(0, 10, 50)
    graph_input = np.column_stack([
        cgpa_range,
        np.full(50, internships),
        np.full(50, projects),
        np.full(50, skills)
    ])

    graph_predictions = model.predict(graph_input)

    fig, ax = plt.subplots()
    ax.plot(cgpa_range, graph_predictions)git
    ax.set_xlabel("CGPA")
    ax.set_ylabel("Package (LPA)")
    ax.set_title("CGPA vs Job Package")

    st.pyplot(fig)

    st.info("📌 Prediction depends on skills, projects & internships along with CGPA.")

st.divider()
st.caption("📘 Machine Learning Mini Project | Streamlit Application")
