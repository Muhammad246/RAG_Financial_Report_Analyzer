# streamlit_app.py
import streamlit as st
import requests
import time

BASE_URL = "http://127.0.0.1:8080"

st.title("SBP Financial Report Analyzer")

query = st.text_input("Enter your query:")

if st.button("Submit Query"):
    # Enqueue job
    response = requests.get(f"{BASE_URL}/chat", params={"query": query})
    job_id = response.json()["job_id"]
    st.write(f"Job queued! Job ID: {job_id}")
    
    # Poll for result
    with st.spinner("Processing..."):
        while True:
            result_resp = requests.get(f"{BASE_URL}/job_status", params={"job_id": job_id})
            if result_resp.status_code == 200:
                result_json = result_resp.json()
                if result_json.get("result") is not None:
                    st.success("Result ready!")
                    st.write(result_json["result"])
                    break
            time.sleep(1)
