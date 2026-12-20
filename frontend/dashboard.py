
import streamlit as st
import requests
import csv
import io
import html
import os
import secrets

from api_client import (
    check_health,
    get_analytics,
    get_leads,
    get_lead,
    create_lead,
    update_status,
    chat,
    search_knowledge
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="NovaTech AI Sales Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# AUTHENTICATION

def require_login():

    expected_password = os.getenv(
        "NOVATECH_DEMO_PASSWORD"
    )

    if not expected_password:
        st.error(
            "Demo access is not configured."
        )
        st.stop()

    if st.session_state.get(
        "demo_authenticated", False
    ):
        return

    st.title("🤖 NovaTech AI")

    st.subheader("Sales Management Portal")

    st.info(
        "Enter your demo access password to continue."
    )

    with st.form(
        "login_form",
        clear_on_submit=True
    ):

        password = st.text_input(
            "Access Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submitted:

        if secrets.compare_digest(
            password.encode("utf-8"),
            expected_password.encode("utf-8")
        ):

            st.session_state[
                "demo_authenticated"
            ] = True

            st.rerun()

        else:

            st.error("Invalid access password.")

    st.stop()


require_login()


if st.sidebar.button(
    "Logout",
    key="demo_logout"
):

    st.session_state.clear()

    st.rerun()

# CUSTOM STYLING

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
}

[data-testid="stMetric"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

[data-testid="stMetric"] label,
[data-testid="stMetricValue"] {
    color: #f8fafc;
}

.sales-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
}

.sales-table th {
    background: #1e293b;
    color: #ffffff;
    padding: 12px;
    text-align: left;
}

.sales-table td {
    padding: 12px;
    border-bottom: 1px solid #475569;
}

.sales-table tr:hover {
    background: rgba(100, 116, 139, 0.15);
}

.chart-track {
    background: #334155;
    height: 24px;
    border-radius: 6px;
    overflow: hidden;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "latest_lead" not in st.session_state:
    st.session_state.latest_lead = None


# HELPER FUNCTIONS

def escape(value):

    return html.escape(
        str(value) if value is not None else "-"
    )


def render_table(records, columns):

    if not records:
        st.info("No customer records available.")
        return

    table = '<table class="sales-table">'

    table += "<thead><tr>"

    for column in columns:

        heading = column.replace("_", " ").title()

        table += f"<th>{escape(heading)}</th>"

    table += "</tr></thead><tbody>"

    for record in records:

        table += "<tr>"

        for column in columns:

            value = record.get(column, "-")

            table += f"<td>{escape(value)}</td>"

        table += "</tr>"

    table += "</tbody></table>"

    st.markdown(
        table,
        unsafe_allow_html=True
    )


def render_chart(values, colors):

    maximum = max(values.values(), default=1)

    if maximum == 0:
        maximum = 1

    for label, count in values.items():

        width = count / maximum * 100

        color = colors.get(
            label,
            "#3b82f6"
        )

        st.markdown(
            f"""
            <div style="margin-bottom:5px">
                <strong>{escape(label)}</strong>
                <span style="float:right">
                    {escape(count)}
                </span>
            </div>

            <div class="chart-track">
                <div style="
                    width:{width}%;
                    height:24px;
                    background:{color};
                    border-radius:6px;">
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def create_csv(records, columns):

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=columns,
        extrasaction="ignore"
    )

    writer.writeheader()

    for record in records:

        safe_record = {}

        for column in columns:

            value = record.get(column, "")

            # Prevent spreadsheet formula injection
            if isinstance(value, str):

                if value.lstrip().startswith(
                    ("=", "+", "-", "@")
                ):
                    value = "'" + value

            safe_record[column] = value

        writer.writerow(safe_record)

    return output.getvalue()


# SIDEBAR

st.sidebar.title("🤖 NovaTech AI")

st.sidebar.caption(
    "Intelligent Sales Management"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "New Lead",
        "Lead Management",
        "Follow-up Drafts",
        "AI Sales Assistant",
        "Knowledge Search"
    ]
)

st.sidebar.divider()


# BACKEND HEALTH CHECK

try:

    health = check_health()

    if health["status"] == "healthy":

        st.sidebar.success(
            "Backend Connected"
        )

except requests.RequestException:

    st.sidebar.error(
        "Backend Disconnected"
    )

    st.error(
        "Start the FastAPI server on port 8000."
    )

    st.stop()


st.sidebar.markdown("""
### Technology Stack

- Gemini AI
- LangChain
- LangGraph
- FastAPI
- PostgreSQL
- NumPy
- Streamlit
""")

st.sidebar.divider()

st.sidebar.caption(
    "Developed by Abhinav Prakash Verma"
)


# DASHBOARD PAGE

def dashboard_page():

    st.title("📊 Sales Dashboard")

    st.caption(
        "Live sales pipeline and customer analytics"
    )

    data = get_analytics()

    categories = data["category_distribution"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Leads",
        data["total_leads"]
    )

    c2.metric(
        "Hot Leads",
        categories["Hot"]
    )

    c3.metric(
        "Average Score",
        data["average_score"]
    )

    c4.metric(
        "Conversion Rate",
        f"{data['conversion_rate']}%"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Lead Categories")

        render_chart(
            categories,
            {
                "Hot": "#ef4444",
                "Warm": "#f59e0b",
                "Cold": "#3b82f6"
            }
        )

    with right:

        st.subheader("Sales Pipeline")

        render_chart(
            data["status_distribution"],
            {
                "New": "#3b82f6",
                "Contacted": "#8b5cf6",
                "Qualified": "#f59e0b",
                "Converted": "#22c55e",
                "Lost": "#ef4444"
            }
        )

    st.divider()

    st.subheader("Recent Customer Leads")

    render_table(
        get_leads()[:10],
        [
            "id",
            "customer_name",
            "category",
            "score",
            "priority",
            "status"
        ]
    )

    if st.button("Refresh Dashboard"):
        st.rerun()


# NEW LEAD PAGE

def new_lead_page():

    st.title("🎯 New Customer Lead")

    st.caption(
        "AI-powered lead qualification and follow-up"
    )

    with st.form("lead_form"):

        name = st.text_input(
            "Customer Name",
            max_chars=150
        )

        email = st.text_input(
            "Customer Email (Optional)",
            max_chars=255
        )

        enquiry = st.text_area(
            "Customer Enquiry",
            height=180,
            max_chars=5000
        )

        submitted = st.form_submit_button(
            "Analyze and Save Lead",
            type="primary"
        )

    if submitted:

        if len(name.strip()) < 2:

            st.warning(
                "Enter a valid customer name."
            )

        elif len(enquiry.strip()) < 10:

            st.warning(
                "Enter a detailed customer enquiry."
            )

        else:

            with st.spinner(
                "AI agent is processing the lead..."
            ):

                result = create_lead(
                    name.strip(),
                    email.strip(),
                    enquiry.strip()
                )

            st.session_state.latest_lead = result

            st.success(
                "Lead analyzed and saved successfully."
            )

    result = st.session_state.latest_lead

    if result:

        lead = result["lead"]

        st.divider()

        st.subheader(
            f"Analysis: {lead['customer_name']}"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Lead Score",
            f"{lead['score']}/100"
        )

        c2.metric(
            "Category",
            lead["category"]
        )

        c3.metric(
            "Priority",
            lead["priority"]
        )

        st.progress(
            lead["score"] / 100
        )

        st.subheader("Customer Requirements")

        st.write(lead["customer_requirement"])

        st.write("Budget:", lead["budget"])

        st.write("Timeline:", lead["timeline"])

        st.subheader("Score Breakdown")

        render_chart(
            {
                "Purchase Intent":
                    lead["purchase_intent_score"],
                "Requirement":
                    lead["requirement_score"],
                "Budget":
                    lead["budget_score"],
                "Timeline":
                    lead["timeline_score"]
            },
            {}
        )

        st.subheader("AI Reasoning")

        st.write(lead["reasoning"])

        st.subheader("Recommended Action")

        st.write(lead["recommended_action"])

        st.subheader("Sales Strategy")

        st.write(lead["sales_strategy"])

        st.subheader("AI Follow-up Draft")

        st.code(
            lead["followup_message"],
            language="text"
        )

        with st.expander(
            "Retrieved Knowledge Sources"
        ):

            for source in result["knowledge_sources"]:

                st.write(source)


# LEAD MANAGEMENT PAGE

def lead_management_page():

    st.title("👥 Lead Management")

    category = st.selectbox(
        "Filter by Category",
        ["All", "Hot", "Warm", "Cold"]
    )

    leads = get_leads(category)

    if not leads:

        st.info("No matching leads.")

        return

    columns = [
        "id",
        "customer_name",
        "customer_email",
        "category",
        "score",
        "priority",
        "status"
    ]

    render_table(
        leads,
        columns
    )

    st.download_button(
        "Download Leads CSV",
        data=create_csv(leads, columns),
        file_name="sales_leads.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("View and Update Lead")

    options = {
        lead["id"]:
            f"{lead['id']} - {lead['customer_name']}"
        for lead in leads
    }

    selected_id = st.selectbox(
        "Select Customer",
        list(options.keys()),
        format_func=lambda item: options[item]
    )

    lead = get_lead(selected_id)

    st.write(
        "Requirement:",
        lead["customer_requirement"]
    )

    st.write(
        "Budget:",
        lead["budget"]
    )

    st.write(
        "Timeline:",
        lead["timeline"]
    )

    st.write(
        "Current Status:",
        lead["status"]
    )

    statuses = [
        "New",
        "Contacted",
        "Qualified",
        "Converted",
        "Lost"
    ]

    new_status = st.selectbox(
        "Update Status",
        statuses,
        index=statuses.index(lead["status"]),
        key=f"status_{selected_id}"
    )

    if st.button(
        "Save Status",
        type="primary"
    ):

        update_status(
            selected_id,
            new_status
        )

        st.rerun()


# FOLLOW-UP PAGE

def followup_page():

    st.title("✉️ AI Follow-up Drafts")

    st.caption(
        "Review customer follow-up messages before sending."
    )

    leads = get_leads()

    if not leads:

        st.info("No leads available.")

        return

    options = {
        lead["id"]:
            f"{lead['customer_name']} ({lead['category']})"
        for lead in leads
    }

    selected_id = st.selectbox(
        "Select Customer",
        list(options.keys()),
        format_func=lambda item: options[item]
    )

    lead = get_lead(selected_id)

    st.write(
        "Customer:",
        lead["customer_name"]
    )

    st.write(
        "Category:",
        lead["category"]
    )

    st.write(
        "Score:",
        lead["score"]
    )

    st.subheader("Generated Follow-up")

    st.code(
        lead["followup_message"],
        language="text"
    )

    st.download_button(
        "Download Follow-up",
        data=lead["followup_message"],
        file_name=f"followup_{selected_id}.txt",
        mime="text/plain"
    )


# AI ASSISTANT PAGE

def assistant_page():

    st.title("💬 AI Sales Assistant")

    st.caption(
        "Gemini + LangGraph + Agentic RAG"
    )

    st.info(
        "Ask about customer leads, pricing, "
        "product features or company policies. "
        "Each API question is independent."
    )

    if st.button("Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("tools"):

                with st.expander("Tools Used"):

                    for tool in message["tools"]:

                        st.code(tool)

    question = st.chat_input(
        "Ask your AI sales assistant...",
        max_chars=3000
    )

    if question and question.strip():

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):

            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Retrieving information..."
            ):

                result = chat(question)

            st.markdown(result["answer"])

            if result["tools_used"]:

                with st.expander("Tools Used"):

                    for tool in result["tools_used"]:

                        st.code(tool)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result["answer"],
                "tools": result["tools_used"]
            }
        )


# KNOWLEDGE SEARCH PAGE

def knowledge_page():

    st.title("🔍 Product Knowledge Search")

    st.caption(
        "Gemini embeddings and NumPy cosine similarity"
    )

    with st.form("search_form"):

        query = st.text_input(
            "Search company knowledge",
            max_chars=2000
        )

        top_k = st.slider(
            "Number of results",
            min_value=1,
            max_value=10,
            value=3
        )

        submitted = st.form_submit_button(
            "Search",
            type="primary"
        )

    if submitted:

        if not query.strip():

            st.warning("Enter a search query.")

            return

        with st.spinner(
            "Searching knowledge base..."
        ):

            results = search_knowledge(
                query,
                top_k
            )

        if not results:

            st.info("No knowledge documents found.")

        for index, result in enumerate(
            results,
            start=1
        ):

            with st.container(border=True):

                st.subheader(
                    f"Result {index}"
                )

                st.write(
                    "Source:",
                    result["source"]
                )

                st.write(
                    "Chunk:",
                    result["chunk_index"]
                )

                st.metric(
                    "Cosine Similarity",
                    round(result["similarity"], 4)
                )

                st.text(result["content"])


# PAGE ROUTER

try:

    if page == "Dashboard":

        dashboard_page()

    elif page == "New Lead":

        new_lead_page()

    elif page == "Lead Management":

        lead_management_page()

    elif page == "Follow-up Drafts":

        followup_page()

    elif page == "AI Sales Assistant":

        assistant_page()

    elif page == "Knowledge Search":

        knowledge_page()

except requests.Timeout:

    st.error(
        "Backend request timed out. "
        "Check the backend logs before retrying."
    )

except requests.HTTPError as error:

    st.error(f"API request failed: {error}")

except requests.RequestException:

    st.error(
        "Unable to connect to the backend."
    )
