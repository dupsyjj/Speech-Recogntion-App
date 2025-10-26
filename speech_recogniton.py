import streamlit as st
import speech_recognition as sr
import time
from datetime import datetime

# -----------------------------
# APP HEADER
# -----------------------------
st.set_page_config(page_title="Speech Recognition App", page_icon="🎙️")
st.image("pngwing.com (15).png", caption="SPEECH RECOGNITION APP", width=400)
st.markdown("<hr><br>", unsafe_allow_html=True)

st.title("🎙️ Improved Speech Recognition App")
st.write("Click below to start recording and transcribing your speech in real-time.")

# -----------------------------
# SESSION STATE VARIABLES
# -----------------------------
if "paused" not in st.session_state:
    st.session_state.paused = False
if "transcription" not in st.session_state:
    st.session_state.transcription = ""

# -----------------------------
# API SELECTION
# -----------------------------
st.subheader("⚙️ Select Speech Recognition API")
api_option = st.selectbox(
    "Choose which API to use:",
    ["Google Speech Recognition", "Sphinx (Offline)"]
)

# -----------------------------
# LANGUAGE SELECTION
# -----------------------------
st.subheader("🌍 Choose Language")
language_option = st.selectbox(
    "Select your speaking language:",
    [
        "en-US (English - US)",
        "fr-FR (French - France)",
        "es-ES (Spanish - Spain)",
        "de-DE (German - Germany)",
        "yo-NG (Yoruba - Nigeria)",
        "ha-NG (Hausa - Nigeria)"
    ]
)
language_code = language_option.split(" ")[0]

# -----------------------------
# PAUSE AND RESUME BUTTONS
# -----------------------------
st.subheader("🎛️ Recording Controls")
col1, col2 = st.columns(2)

with col1:
    if st.button("⏸️ Pause"):
        st.session_state.paused = True
        st.warning("Recording paused.")

with col2:
    if st.button("▶️ Resume"):
        st.session_state.paused = False
        st.success("Recording resumed.")

# -----------------------------
# SPEECH RECOGNITION FUNCTION
# -----------------------------
def transcribe_speech(api_choice, language):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        with st.spinner("🎧 Calibrating background noise... Please wait."):
            time.sleep(2)
            r.adjust_for_ambient_noise(source, duration=1)

        st.info("🎤 Speak now...")
        audio_text = r.listen(source)

        with st.spinner("🔄 Transcribing your voice to text..."):
            time.sleep(2)

        try:
            if api_choice == "Google Speech Recognition":
                text = r.recognize_google(audio_text, language=language)
            elif api_choice == "Sphinx (Offline)":
                text = r.recognize_sphinx(audio_text, language=language)
            else:
                text = "API not supported."
            return text

        except sr.UnknownValueError:
            return "❌ Sorry, I could not understand the audio."
        except sr.RequestError as e:
            return f"⚠️ Could not request results; check your internet. Error: {e}"
        except sr.WaitTimeoutError:
            return "⏰ Listening timed out. Try again."
        except Exception as e:
            return f"An unexpected error occurred: {str(e)}"

# -----------------------------
# START RECORDING BUTTON
# -----------------------------
if not st.session_state.paused:
    if st.button("🎙️ Start Recording"):
        your_words_in_text = transcribe_speech(api_option, language_code)
        st.session_state.transcription = your_words_in_text
        st.success("✅ Transcription complete!")

# -----------------------------
# DISPLAY & SAVE TRANSCRIPTION
# -----------------------------
if st.session_state.transcription:
    st.subheader("📝 Transcribed Text")
    st.text_area("Your Transcription:", st.session_state.transcription, height=200)

    # Save to file
    if st.button("💾 Save Transcription"):
        filename = f"transcription_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(st.session_state.transcription)
        st.success(f"✅ Saved as {filename}")

    # Optional download (for Streamlit Cloud)
    st.download_button(
        label="⬇️ Download Transcription",
        data=st.session_state.transcription.encode("utf-8"),
        file_name=f"transcription_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain"
    )

# -----------------------------
# END OF APP
# -----------------------------
st.markdown("<br><hr><center>Built with ❤️ using Streamlit & SpeechRecognition</center>", unsafe_allow_html=True)
