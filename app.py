import streamlit as st
import pandas as pd

# ---------------------------------
# LOAD DATABASE
# ---------------------------------

df = pd.read_csv("emergency_data.csv")

# Clean spaces
df["Province"] = df["Province"].str.strip()
df["Category"] = df["Category"].str.strip()

# ---------------------------------
# PAGE SETTINGS
# ---------------------------------

st.set_page_config(
    page_title="SOS Connect Pakistan",
    page_icon="🆘",
    layout="centered"
)

# ---------------------------------
# TITLE
# ---------------------------------

st.title("🆘 SOS Connect Pakistan")

st.write(
    "Your personal emergency information directory for Pakistan."
)

st.write(
    "Select your region and emergency type to find help information."
)

st.divider()

# ---------------------------------
# PROVINCE SELECTION
# ---------------------------------

province_list = sorted(df["Province"].unique())

selected_province = st.selectbox(
    "📍 Select Province / Region",
    ["Choose an option"] + province_list
)

# ---------------------------------
# FILTER BY PROVINCE
# ---------------------------------

if selected_province == "Choose an option":
    province_data = pd.DataFrame()
else:
    province_data = df[df["Province"] == selected_province]

# ---------------------------------
# CATEGORY SELECTION
# ---------------------------------

if province_data.empty:
    category_list = []
else:
    category_list = sorted(province_data["Category"].unique())

selected_category = st.selectbox(
    "🚨 Select Emergency Type",
    ["Choose an option"] + category_list
)

# ---------------------------------
# FIND EMERGENCY DETAILS
# ---------------------------------

if (
    selected_province == "Choose an option"
    or selected_category == "Choose an option"
):
    emergency_data = pd.DataFrame()
else:
    emergency_data = province_data[
        province_data["Category"] == selected_category
    ]

# ---------------------------------
# DISPLAY RESULT
# ---------------------------------

if not emergency_data.empty:

    row = emergency_data.iloc[0]

    st.divider()

    st.subheader("🚨 Emergency Information")

    st.info(
        f"Emergency Type: {row['Category']}"
    )

    st.write(
        f"🏢 **Department:** {row['Department']}"
    )

    phone = str(row["Phone"])

    if phone.isdigit():
        st.markdown(
            f"📞 **Call Now:** [{phone}](tel:{phone})"
        )
    else:
        st.write(
            f"📞 **Phone:** {phone}"
        )

    st.write(
        f"⚠️ **Priority:** {row['Priority']}"
    )

    st.subheader("Immediate Steps")

    st.success(
        row["Immediate Steps"]
    )

    st.subheader("Safety Advice")

    st.warning(
        row["Safety Advice"]
    )

else:
    if (
        selected_province == "Choose an option"
        or selected_category == "Choose an option"
    ):
        st.info("Please select a province and an emergency type.")
    else:
        st.error("No information found for this emergency.")

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "Thank you for using SOS Connect Pakistan 🆘"
)