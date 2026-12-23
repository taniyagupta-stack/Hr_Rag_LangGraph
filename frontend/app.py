
import streamlit as st
import httpx
import uuid

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 HR Policy Assistant")
st.caption("Ask questions about company HR policies.")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Initialize unique session ID
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # Display sources for assistant messages
        if message["role"] == "assistant" and message.get("sources"):
            st.caption("Sources: " + ", ".join(message["sources"]))


# Chat input
question = st.chat_input("Ask your HR policy question...")


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)


    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching HR policies..."):

            try:
                response = httpx.post(
                    API_URL,
                    json={
                        "question": question,
                        "session_id": st.session_state.session_id
                    },
                    timeout=120.0
                )

                response.raise_for_status()

                data = response.json()

                answer = data["answer"]
                sources = data.get("sources", [])

            except httpx.HTTPError as error:

                answer = (
                    "Unable to connect to the HR chatbot API. "
                    "Please check whether the backend is running."
                )

                sources = []

                st.error(str(error))

            except (ValueError, KeyError):

                answer = "The API returned an unexpected response."
                sources = []


        # Display answer
        st.markdown(answer)

        # Display source filenames
        if sources:
            st.caption("Sources: " + ", ".join(sources))


    # Save assistant response and sources
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
