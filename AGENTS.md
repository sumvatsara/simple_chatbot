# My Plan

This plan outlines the steps to create a multi-user chatbot web-browser frontend for a large language model (LLM).

## Pahse 1: Setup

**Objective:** Set up UV virtual environment and dependencies

1. **Initialize UV:**
    *   **Action:** `uv init`

2. **Install Python:**
    *   **Action:** `uv python install 3.12`

3. **Install Dependencies:**
    *   **Action:** `uv add streamlit`

## Phase 3: Background learning

**Objective:** To learn background knowledge about technologies used in the implementation of this project

1. **Learn about Streamlit:**
*   **About this step:** Use `Context7 MCP` to lean about Streamlit. Context7 pulls up-to-date, version-specific documentation and code examples straight from the source.
    *   **Action 1:** `context7 resolve-library-id Streamlit`
    *   **Action 2:** `context7 get-library-docs`

## Phase 3: Implementation

**Objective:** Implement the multi-user chatbot web-browser frontend for LLM

1. **Implement Authentication:**
    *   **About this step:** Since multiple users will be using this chatbot, individual users need to be authenticated using a username and password. Keep the approach to this as simple as possible.
    *   **Authentication Implementation Details:** The authentication was implemented by creating two Python files: `authentication.py` and `app.py`.
    *   **`authentication.py`** This file handles the authentication logic. It defines a `login` function that presents a username and password input, and a `logout` function. The `login` function checks for hardcoded credentials of `user1` and `user2`. Upon successful login, it sets a session state variable `logged_in` to `True` and forces a rerun of the application to display the main content.
        *   **Important Note:** When a user logs out, the session state related to the user's session, such as chat history (`messages`), must be cleared. This is to prevent data from one user's session being visible to another user.
    *   **`app.py`** This is the main application file. It checks the `logged_in` session state variable. If the user is not logged in, it calls the `login` function from `authentication.py`. If the user is logged in, it displays a welcome message and a logout button.
    *   **Running the Application** The application is started with the command `uv run streamlit run app.py --server.headless true &`.
    *   **User Credentials** The hardcoded credentials are:
        *   Username: `user1`, Password: `secret1`
        *   Username: `user2`, Password: `secret2`

**2. Implement Chat Interface**
    *   **About this step:** Create a chat interface that takes user input and displays a hardcoded response to simulate an LLM call.
    *   **Action:**
        *   Create a new `interface.py` script.
        *   In `interface.py`, create a function that displays the chat interface.
        *   The chat interface should include a chat input component.
        *   When the user enters a message, display the message in the chat history.
        *   Display a hardcoded response from the "LLM" in the chat history.
        *   Modify `app.py` to call the function from `interface.py` when the user is logged in.

**3. Connect to Local LLM (OpenAI compatible, async, with streaming)**
    *   **About this step:** Modify the existing connection to the local LLM to support response streaming. This will provide a better user experience by displaying the LLM's response as it is being generated.
    *   **Action:**
        *   Modify `interface.py`:
            *   The `get_llm_response` function will be updated to become an `async generator` function.
            *   Inside `get_llm_response`, the call to `client.chat.completions.create` will be modified to include the `stream=True` parameter.
            *   The function will then iterate over the response stream (`for chunk in response:`) and `yield` the content of each chunk.
            *   In the `chat_interface` function, the call to `get_llm_response` will be wrapped with `st.write_stream` to render the streamed response directly into the chat message container.
            *   The logic for appending the full message to the session state will be updated to accumulate the streamed chunks into a full response string.