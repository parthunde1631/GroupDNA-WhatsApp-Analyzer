
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
from datetime import datetime
import re

st.set_page_config(
    page_title="GroupDNA",
    page_icon="💬",
    layout="wide"
)

st.title("💬 GroupDNA")
st.subheader("WhatsApp Chat Analyzer")

st.write(
    "Upload your WhatsApp chat export "
    "to analyse group communication patterns."
)

uploaded_file = st.file_uploader(
    "Upload WhatsApp Chat (.txt)",
    type=["txt"]
)

if uploaded_file is not None:

    lines = uploaded_file.read().decode(
        "utf-8-sig"
    ).splitlines()

    messages = []

    for line in lines:

        match = re.match(
            r'^(\d{1,2}/\d{1,2}/\d{2,4}), '
            r'(\d{1,2}:\d{2}) - (.*)$',
            line
        )

        if match:

            date, time, message_text = match.groups()

            if ": " in message_text:

                sender, message = message_text.split(
                    ": ", 1
                )

                messages.append({
                    "date": date,
                    "time": time,
                    "sender": sender,
                    "message": message
                })

    if messages:

        df = pd.DataFrame(messages)

        total_messages = len(df)
        total_participants = df["sender"].nunique()

        st.success("Chat uploaded and analysed!")

        col1, col2 = st.columns(2)

        col1.metric("Total Messages", total_messages)
        col2.metric("Participants", total_participants)

        st.subheader("Participant Activity")

        activity = df["sender"].value_counts()

        st.bar_chart(activity)

        st.subheader("Most Active Participant")

        st.write(activity.index[0])

        st.subheader("Popular Words")

        words = Counter()

        for message in df["message"]:

            for word in re.findall(
                r'\b[a-zA-Z]{3,}\b',
                message.lower()
            ):
                words[word] += 1

        st.write(words.most_common(15))

    else:

        st.warning("No valid messages found in this file.")
