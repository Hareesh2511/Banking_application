import streamlit as st
import pandas as pd

st.title("💰 Indian's Banking")

# Sample account data
data = {
    "Account Name": ["Hareesh", "Ravi", "Sita"],
    "Balance": [5000, 3000, 7000],
    "Account Type": ["Savings", "Current", "Savings"]
}

df = pd.DataFrame(data)

# Show table
st.subheader("Accounts Overview")
st.table(df)

# Deposit / Withdraw
st.subheader("Update Balance")
account = st.selectbox("Select Account", df["Account Name"])
transaction_type = st.radio("Transaction Type", ["Deposit", "Withdraw"])
amount = st.number_input("Amount", min_value=0)

if st.button("Submit"):
    idx = df[df["Account Name"] == account].index[0]
    if transaction_type == "Deposit":
        df.at[idx, "Balance"] += amount
        st.success(f"Deposited {amount} to {account}'s account!")
    else:
        if df.at[idx, "Balance"] >= amount:
            df.at[idx, "Balance"] -= amount
            st.success(f"Withdrew {amount} from {account}'s account!")
        else:
            st.error("Insufficient balance!")

    st.table(df)
