# pip install streamlit
# Run with: streamlit run grade_calculator.py

import streamlit as st

st.set_page_config(page_title="📘 Grade Calculator", page_icon="📘")

st.title("📘 Student Grade Calculator")

# --- User Inputs ---
absences = st.number_input("Absences", min_value=0, step=1)
prelim_exam = st.number_input("Prelim Exam (0-100)", 0.0, 100.0)
quizzes = st.number_input("Quizzes (0-100)", 0.0, 100.0)
requirements = st.number_input("Requirements (0-100)", 0.0, 100.0)
recitation = st.number_input("Recitation (0-100)", 0.0, 100.0)

# --- Compute Button ---
if st.button("Compute"):
    if absences >= 4:
        st.error("❌ FAILED (4 or more absences)")
    else:
        # Attendance
        attendance = max(0, 100 - absences * 10)

        # Class standing
        standing = 0.4 * quizzes + 0.3 * requirements + 0.3 * recitation

        # Prelim grade
        prelim = 0.6 * prelim_exam + 0.1 * attendance + 0.3 * standing
        st.success(f"📘 Prelim Grade: {prelim:.2f}")

        # --- Function to calculate required midterm & finals ---
        def calc_required(target, prelim):
            prelim_part = 0.2 * prelim
            need = target - prelim_part
            return {
                "Midterm = Finals": (need / 0.8) if 0 <= need/0.8 <= 100 else None,
                "Finals = 100 → Midterm": ((need - 50) / 0.3) if 0 <= (need-50)/0.3 <= 100 else None,
                "Midterm = 100 → Finals": ((need - 30) / 0.5) if 0 <= (need-30)/0.5 <= 100 else None
            }

        # --- Show Targets ---
        for target, label in [(75, "Passing (75%)"), (90, "Dean’s Lister (90%)")]:
            st.subheader(f"🎯 {label}")
            calc = calc_required(target, prelim)
            for k, v in calc.items():
                st.write(f"- {k}: {v:.2f}" if v is not None else f"- {k}: Not possible")
