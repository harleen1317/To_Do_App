
import streamlit as st
import to_do

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="My Little Planner",
    page_icon="🎀",
    layout="wide"
)


# =====================================
# PASTEL PINTEREST-STYLE DESIGN
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #FFF8FC;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #A65D83 !important;
    font-family: 'Trebuchet MS', sans-serif;
}

p, label {
    color: #76546B;
}

.stTextInput input {
    background-color: #FFF0F6 !important;
    color: #5C344B !important;
    border-radius: 12px;
    border: 1px solid #D9A9C0;
}

.stTextInput input::placeholder {
    color: #98758A !important;
    opacity: 1;
}

.stButton button {
    background-color: #E8B8D0;
    color: #6F3D59;
    border-radius: 12px;
    border: none;
    font-weight: bold;
    width: 100%;
}

.stButton button:hover {
    background-color: #D99BBC;
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #FCEAF3;
    border: 1px solid #F5D6E5;
    padding: 18px;
    border-radius: 16px;
}

div[data-testid="stMetricValue"] {
    color: #A65D83;
}

hr {
    border-color: #F1DCE8;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION STATE AND OLD TASK CONVERSION
# =====================================

if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Convert old string-format tasks to dictionaries.
# Also add IDs to older dictionary-format tasks.

converted_tasks = []

for index, task in enumerate(st.session_state.tasks, start=1):

    if isinstance(task, str):
        converted_tasks.append({
            "id": index,
            "name": task,
            "completed": False
        })

    elif isinstance(task, dict):
        converted_tasks.append({
            "id": task.get("id", index),
            "name": task.get("name", ""),
            "completed": task.get("completed", False)
        })

st.session_state.tasks = converted_tasks

tasks = st.session_state.tasks


# =====================================
# COMPLETION CALLBACK
# =====================================

def change_completion(task_id):

    checked = st.session_state[f"completed_{task_id}"]

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = checked
            break


# =====================================
# HEADER
# =====================================

st.title("🎀 My Little Planner")

st.subheader("Hello, beautiful! 🌷")

st.write(
    "A little progress every day adds up. "
    "Plan your day and make it beautiful!"
)

st.divider()


# =====================================
# DASHBOARD STATISTICS
# =====================================

total_tasks = len(tasks)

completed_tasks = sum(
    1 for task in tasks if task["completed"]
)

pending_tasks = total_tasks - completed_tasks

progress = (
    completed_tasks / total_tasks
    if total_tasks > 0 else 0
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🌸 Total Tasks", total_tasks)

with col2:
    st.metric("💗 Completed", completed_tasks)

with col3:
    st.metric("✨ Pending", pending_tasks)

st.subheader("Your Daily Progress 🌷")

st.progress(progress)

st.caption(
    f"{completed_tasks} out of {total_tasks} tasks completed"
)

st.divider()


# =====================================
# ADD TASK
# =====================================

st.header("📝 Add a New Task")

with st.form("add_task_form", clear_on_submit=True):

    new_task = st.text_input(
        "What do you need to do today?",
        placeholder="e.g. Complete Python project..."
    )

    add_button = st.form_submit_button("＋ Add My Task")

    if add_button:

        if new_task.strip():

            to_do.add_task(tasks, new_task.strip())

            st.success("Your task has been added! 💗")
            st.rerun()

        else:
            st.warning("Please enter a task first.")


st.divider()


# =====================================
# VIEW AND COMPLETE TASKS
# =====================================

st.header("🌷 My Tasks")

if tasks:

    pending_tab, completed_tab = st.tabs(
        ["✨ Pending Tasks", "💗 Completed Tasks"]
    )

    with pending_tab:

        pending_found = False

        for task in tasks:

            if not task["completed"]:

                pending_found = True

                st.checkbox(
                    task["name"],
                    value=False,
                    key=f"completed_{task['id']}",
                    on_change=change_completion,
                    args=(task["id"],)
                )

        if not pending_found:
            st.success("All tasks completed! Amazing work! 🎉")

    with completed_tab:

        completed_found = False

        for task in tasks:

            if task["completed"]:

                completed_found = True

                st.markdown(
                    f"💗 ~~{task['name']}~~"
                )

        if not completed_found:
            st.info("No completed tasks yet. Keep going! 🌸")

else:
    st.info("Your task list is empty. Add your first task! 🎀")


st.divider()


# =====================================
# UPDATE TASK
# =====================================

st.header("✏️ Update a Task")

if tasks:

    selected_update_id = st.selectbox(
        "Select the task you want to update",
        options=[task["id"] for task in tasks],
        format_func=lambda task_id: next(
            task["name"] for task in tasks
            if task["id"] == task_id
        ),
        key="update_select"
    )

    updated_name = st.text_input(
        "Enter the new task name",
        key="updated_name"
    )

    if st.button("Update Task", key="update_button"):

        if updated_name.strip():

            success = to_do.update_task(
                tasks,
                selected_update_id,
                updated_name.strip()
            )

            if success:
                st.success("Task updated successfully! 🌷")
                st.rerun()

        else:
            st.warning("Please enter the new task name.")

else:
    st.info("Add a task first to use Update.")


st.divider()


# =====================================
# DELETE TASK
# =====================================

st.header("🗑️ Delete a Task")

if tasks:

    selected_delete_id = st.selectbox(
        "Select the task you want to delete",
        options=[task["id"] for task in tasks],
        format_func=lambda task_id: next(
            task["name"] for task in tasks
            if task["id"] == task_id
        ),
        key="delete_select"
    )

    if st.button("Delete Task", key="delete_button"):

        success = to_do.delete_task(
            tasks,
            selected_delete_id
        )

        if success:
            st.success("Task deleted successfully! 💗")
            st.rerun()

else:
    st.info("No tasks available to delete.")


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    "<center>Made with ♡ and a little ambition 🎀</center>",
    unsafe_allow_html=True
)

