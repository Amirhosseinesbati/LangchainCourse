"""Check the real Streamlit UI without starting a browser or external server."""
from pathlib import Path
from streamlit.testing.v1 import AppTest


def check():
    at = AppTest.from_file(str(Path(__file__).with_name("app.py")),default_timeout=15).run()
    assert len(at.exception) == 0
    assert "هیچ پیامی ارسال نمی‌شود" in at.caption[0].value
    at.selectbox(key="topic").set_value("returns")
    at.button(key="propose").click().run()
    assert "seven days" in at.text_area[0].value
    at.text_area[0].set_value("Reviewer corrected the draft.")
    at.button(key="save").click().run()
    assert at.text_area[0].value == "Reviewer corrected the draft."
    at.button(key="restore").click().run()
    assert "seven days" in at.text_area[0].value
    at.selectbox(key="topic").set_value("unknown")
    at.button(key="propose").click().run()
    assert len(at.error) == 1 and "تغییر نکرد" in at.error[0].value
    assert "seven days" in at.text_area[0].value
    at.button(key="flag").click().run()
    assert len(at.success) == 1
    assert len(at.exception) == 0


if __name__ == "__main__":
    check()
    print("PASS draft, edit, restore, missing source and revision feedback")
