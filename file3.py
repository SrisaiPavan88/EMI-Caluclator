import streamlit as st
loan = st.number_input("enter the loan amount")
tenure = st.number_input("enter the loan period in years")
ROI = st.number_input("enter the raye of intrest anually")

if st.button("Calculate EMI"):
    monthly_ROI = ROI/(12*100)
    tenure_in_months = tenure*12
    
    emi = loan*monthly_ROI*((1+monthly_ROI)**tenure_in_months)/(((1+monthly_ROI)**tenure_in_months)-1)
    total_emi = emi*tenure_in_months
    total_intrest = total_emi-loan

    st.write(f"EMI amount per month will be: {emi:,.2f}")
    st.write(f"Total intrest you gonna pay is: {total_intrest:,.2f}")
    st.write(f"total amount you gonna pay is: {total_emi:,.2f}")