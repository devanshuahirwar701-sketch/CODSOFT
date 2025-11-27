import streamlit as st

st.title("Calculator")

int_input1 = st.number_input("Enter the First Number:", value=0)
int_input2 = st.number_input("Enter the Second Number:", value=0)

operation = st.selectbox("Select Operation:", ("Addition", "Substraction", "Multiplication", "Division"))

if st.button("Calculate"):
    if operation == "Addition":
        results = int_input1 + int_input2
        st.success(f"The result of addition is : {results}")

    elif operation == "Substraction":
        results = int_input1 - int_input2
        st.success(f"The result of substraction is : {results}")

    elif operation == "Multiplication":
        results = int_input1 * int_input2
        st.success(f"The result of multiplication is : {results}")
    
    elif operation =="Division":
        if int_input2 == 0:
            st.error("Division by zero is not allowed.")
        else:
            results = int_input1/int_input2
            st.success(f"The result of division is : {results}")
    st.success("Calculation Completed!")