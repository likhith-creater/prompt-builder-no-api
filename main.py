import streamlit as st

st.set_page_config(page_title="Prompt Builder — No API", page_icon="🧩", layout="wide")

st.title("🧩 Prompt Builder & Testing Workspace")
st.caption("Build structured prompts without an API key. Copy the prompt and test it directly in ChatGPT.")

# Examples help a beginner understand what belongs in each field.
EXAMPLES = {
    "Programming tutor": {
        "role": "Act as an experienced Python programming teacher.",
        "character": "Patient, friendly, encouraging, and beginner-friendly.",
        "context": "I am a college student who knows basic Python syntax but is new to this topic.",
        "task": "Teach me Python functions.",
        "constraints": "Use simple English. Avoid unexplained technical terms. Use practical examples.",
        "format": "1. Definition\n2. Why it is used\n3. Syntax\n4. Example code\n5. Output\n6. Real-world use"
    },
    "Interview coach": {
        "role": "Act as a technical interviewer and interview coach.",
        "character": "Professional, supportive, and constructive.",
        "context": "I am preparing for an entry-level software developer interview.",
        "task": "Conduct a Python interview practice session.",
        "constraints": "Ask one question at a time. Wait for my answer. Give feedback and a better answer after I respond.",
        "format": "Question → Wait for my answer → Evaluation → Suggested answer"
    },
    "Project mentor": {
        "role": "Act as a senior AI engineer mentoring a student developer.",
        "character": "Practical, clear, and honest. Explain decisions rather than simply giving code.",
        "context": "I am building a beginner-level AI project using Python.",
        "task": "Help me plan and implement a text classification project.",
        "constraints": "Break the work into small steps. Explain each library. Do not skip setup instructions.",
        "format": "1. Goal\n2. Folder structure\n3. Libraries\n4. Implementation steps\n5. Code\n6. Testing"
    }
}

if "values" not in st.session_state:
    st.session_state.values = {
        "role": "", "character": "", "context": "", "task": "",
        "constraints": "", "format": "", "extra": ""
    }

with st.sidebar:
    st.header("⚡ Quick start")
    choice = st.selectbox("Load an example", ["Start from scratch", *EXAMPLES.keys()])
    if st.button("Load example"):
        if choice in EXAMPLES:
            st.session_state.values.update(EXAMPLES[choice])
            st.rerun()
        else:
            st.session_state.values = {k: "" for k in st.session_state.values}
            st.rerun()
    st.markdown("---")
    st.info("No API key, internet call, or paid model connection is used by this project.")
    st.caption("This tool builds the prompt. To get an AI answer, copy it into ChatGPT or another AI chat.")

st.subheader("1. Define your prompt")
left, right = st.columns(2)

with left:
    st.text_input("Role — Who should the AI act as?",
                  key="role", placeholder="Example: Act as a senior data scientist.")
    st.text_input("Character / personality — What should the AI's style be?",
                  key="character", placeholder="Example: Patient, practical, and encouraging.")
    st.text_area("Context — What background should the AI know?",
                 key="context", height=120,
                 placeholder="Example: I am a beginner and know basic Python.")
    st.text_area("Task — What exactly should the AI do?",
                 key="task", height=140,
                 placeholder="Example: Explain logistic regression with a real-world example.")

with right:
    st.text_area("Constraints — What rules should it follow?",
                 key="constraints", height=120,
                 placeholder="Example: Use simple English. Avoid jargon. Keep it accurate.")
    format_choice = st.selectbox(
        "Output format",
        ["Detailed explanation", "Bullet points", "Numbered steps", "Table",
         "JSON", "Code with explanation", "Custom"]
    )
    custom_format = ""
    if format_choice == "Custom":
        custom_format = st.text_area("Describe your required format", height=90)
    st.text_area("Extra instructions (optional)",
                 key="extra", height=110,
                 placeholder="Example: End with 3 revision questions.")

format_instructions = {
    "Detailed explanation": "Present the answer with clear headings and detailed explanations.",
    "Bullet points": "Present the answer as concise bullet points.",
    "Numbered steps": "Present the answer as numbered, sequential steps.",
    "Table": "Present the key information in a well-organized table, followed by any necessary explanation.",
    "JSON": "Return valid JSON only. Do not include Markdown fences or text outside the JSON.",
    "Code with explanation": "Provide working code, then explain it step by step and show an example output."
}
selected_format = custom_format.strip() if format_choice == "Custom" else format_instructions[format_choice]

sections = [
    ("ROLE", st.session_state.role),
    ("CHARACTER / TONE", st.session_state.character),
    ("CONTEXT", st.session_state.context),
    ("TASK", st.session_state.task),
    ("CONSTRAINTS", st.session_state.constraints),
    ("OUTPUT FORMAT", selected_format),
    ("ADDITIONAL INSTRUCTIONS", st.session_state.extra),
]
prompt_parts = [f"{label}:\n{value.strip()}" for label, value in sections if value and value.strip()]
generated_prompt = "\n\n".join(prompt_parts)

st.markdown("---")
st.subheader("2. Generated prompt")
if generated_prompt:
    st.code(generated_prompt, language="text")
    st.download_button(
        "⬇️ Download prompt as .txt",
        data=generated_prompt,
        file_name="my_prompt.txt",
        mime="text/plain"
    )
    st.caption("Copy the prompt above and paste it into this ChatGPT conversation to test it.")
else:
    st.info("Fill in at least the Task field to generate your prompt.")

st.subheader("3. Prompt quality checklist")
checklist = [
    ("Role is clear", bool(st.session_state.role.strip())),
    ("Context is useful", bool(st.session_state.context.strip())),
    ("Task is specific", bool(st.session_state.task.strip())),
    ("Constraints are clear", bool(st.session_state.constraints.strip())),
    ("Output format is defined", bool(selected_format.strip())),
]
cols = st.columns(len(checklist))
for col, (label, done) in zip(cols, checklist):
    with col:
        st.metric(label, "Ready" if done else "Add")

st.markdown("---")
st.subheader("4. Test it here in ChatGPT")
st.markdown("""
1. Generate your prompt above.
2. Copy the generated text.
3. Paste it into the ChatGPT message box and send it.
4. Observe the answer.
5. Change one field at a time (for example, role or output format) and test again.
6. Compare the results. A longer prompt is not automatically better; useful, specific instructions matter most.
""")

with st.expander("What each field means"):
    st.markdown("""
    - **Role:** The expertise or job you want the AI to take on.
    - **Character / personality:** The tone or communication style.
    - **Context:** Background details needed to answer well.
    - **Task:** The actual work you want completed.
    - **Constraints:** Rules, boundaries, length, audience, or things to avoid.
    - **Output format:** The structure of the answer, such as a table, steps, JSON, or code.
    - **Extra instructions:** Any final requirements not covered above.
    """)

st.caption("Learning project • Prompt Engineering • No API integration")
