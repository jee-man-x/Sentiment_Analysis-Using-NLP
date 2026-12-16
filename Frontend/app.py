import requests
import streamlit as st


st.set_page_config(
    page_title="Sentiment Analyzer",
    page_icon="💬",
    layout="centered",
)

st.title("Sentiment Analyzer")
st.write("Enter a tweet or opinion to see whether it reads as positive or negative.")

with st.sidebar:
    st.header("API settings")
    api_url = st.text_input(
        "FastAPI URL",
        value="http://127.0.0.1:8000",
        help="The base URL where the FastAPI server is running.",
    ).strip().rstrip("/")

with st.form("sentiment_form"):
    tweet = st.text_area(
        "Text to analyze",
        placeholder="Type a tweet or opinion...",
        max_chars=5000,
        height=160,
    )
    submitted = st.form_submit_button("Analyze sentiment", type="primary")

if submitted:
    if not tweet.strip():
        st.warning("Enter some text before submitting.")
    elif not api_url:
        st.error("Enter the FastAPI URL in the sidebar.")
    else:
        try:
            response = requests.post(
                f"{api_url}/predict",
                json={"tweet": tweet},
                timeout=30,
            )
            response.raise_for_status()
            result = response.json()
            prediction = result.get("prediction") if isinstance(result, dict) else None
            if not isinstance(prediction, str):
                st.error("The API response did not contain a valid prediction.")
            elif prediction.startswith("Positive"):
                st.success(prediction)
            else:
                st.info(prediction)
        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to FastAPI. Start the API and check its URL "
                "in the sidebar."
            )
        except requests.exceptions.Timeout:
            st.error("The API took too long to respond. Please try again.")
        except requests.exceptions.HTTPError as error:
            try:
                error_body = response.json()
                detail = (
                    error_body.get("detail", str(error))
                    if isinstance(error_body, dict)
                    else str(error)
                )
            except ValueError:
                detail = str(error)
            st.error(f"The API returned an error: {detail}")
        except ValueError:
            st.error("The API returned an invalid JSON response.")
        except requests.exceptions.RequestException as error:
            st.error(f"Could not send the request: {error}")
