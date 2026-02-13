import streamlit as st
st.title("Password Validation and Encryption")

password = st.text_input("Enter password: ", type="password")

if st.button("Validate and Encrypt"):
    if password=="":
        st.warning("Please enter a password.")
    elif len(password) <=8:
        st.error("Password must be atleast 8 char.")
    elif password[4] not in "12345":
        st.error("5th character must be 1-5 range.")
    elif not password.isalnum():
        st.error("Must contain alphabet and numeric.")

    else:
        has_upper = any(i.isupper() for i in password)
        has_lower = any(i.islower() for i in password)

        if not (has_upper and has_lower):
            st.error("Must contain 1 upper and 1 lower.")
        else:
            encrypted_password = password.replace("A","@")
            encrypted_password = password.replace("b","1")
            encrypted_password = password.replace("a","B")

            st.success("Thank you for entering valid password.")
            st.write("The Encrypted Password: ")
            st.code(encrypted_password)
            


    
# if len(p) > 8 and p[4].isdigit() and p.isalnum():
#     p = p.replace('a','B').replace('A','@').replace('B','1')
#     print("Valid Password ✅")
#     print("Modified:", p)
# else:
#     print("Invalid Password ❌")