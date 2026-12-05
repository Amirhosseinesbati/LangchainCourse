"""Small Streamlit teaching UI: known-topic drafts, correction and undo."""
import re

import streamlit as st

from projects.agent_ui.draftdesk import DraftDesk

st.set_page_config(page_title="میز پیش‌نویس", layout="centered")
st.title("میز پیش‌نویس")
st.caption("نمونهٔ محلی آموزشی. هیچ پیامی ارسال نمی‌شود.")

if "desk" not in st.session_state:
    st.session_state["desk"] = DraftDesk()
desk = st.session_state["desk"]

topic = st.selectbox("موضوع", ["hours", "returns", "unknown"], key="topic")
if st.button("ساخت پیش‌نویس", key="propose"):
    status = st.status("در حال خواندن منبع آموزشی", state="running")
    try:
        version = desk.propose(topic, desk.current.number)
    except KeyError:
        status.update(label="شاهدی پیدا نشد", state="error")
        st.error("منبعی برای این موضوع نداریم؛ پیش‌نویس موجود تغییر نکرد.")
    else:
        status.update(label="پیش‌نویس ساخته شد؛ ارسال نشد", state="complete")
        st.write_stream(iter(re.findall(r"\S+\s*|\s+", version.text)))

current = desk.current
st.caption(f"نسخهٔ محلی: {current.number}")
if current.number > 0:
    edited = st.text_area("اصلاح پیش‌نویس", value=current.text, key=f"draft_{current.number}")
    if st.button("ذخیرهٔ اصلاح", key="save"):
        try:
            desk.edit(edited, current.number)
        except ValueError:
            st.error("اصلاح باید بین ۱ تا ۱۰۰۰ نویسه باشد.")
        else:
            st.rerun()
    if current.number > 1 and st.button("بازیابی نسخهٔ قبلی", key="restore"):
        desk.restore(current.number-1, current.number)
        st.rerun()
    if st.button("نیازمند اصلاح", key="flag"):
        desk.record_feedback("needs_correction", current.number)
        st.success(f"بازخورد برای نسخهٔ {current.number} ثبت شد.")
