from langchain_core.messages import HumanMessage

from app.agents.assistant_graph import sales_assistant

from app.config import GEMINI_MODEL

from app.agents.graph import sales_agent

from app.repository import (
    save_lead,
    get_all_leads,
    get_lead_by_id,
    get_leads_by_category,
    update_lead_status
)


def process_new_lead():

    customer_name = input(
        "\nCustomer name: "
    ).strip()

    customer_email = input(
        "Customer email (optional): "
    ).strip()

    enquiry = input(
        "Customer enquiry: "
    ).strip()

    if not customer_name or not enquiry:

        print("Customer name and enquiry are required.")

        return

    if len(customer_name) > 150:

        print("Customer name is too long.")

        return

    if len(customer_email) > 255:

        print("Customer email is too long.")

        return

    print("\nExecuting agent workflow...\n")

    result = sales_agent.invoke(
        {
            "enquiry": enquiry
        }
    )

    analysis = result["analysis"]

    lead_id = save_lead(
        customer_name=customer_name,
        customer_email=customer_email or None,
        result=result
    )

    print("\n" + "=" * 60)
    print("LEAD SAVED SUCCESSFULLY")
    print("=" * 60)

    print(f"Lead ID: {lead_id}")
    print(f"Customer: {customer_name}")
    print(f"Category: {analysis.category}")
    print(f"Score: {analysis.score}/100")
    print(f"Priority: {result['priority']}")

    print("\nReasoning:")
    print(analysis.reasoning)

    print("\nRecommended Action:")
    print(analysis.recommended_action)

    print("\nAI-Generated Follow-up Draft:")
    print(result["followup_message"])

    print("\nRetrieved Knowledge Sources:")

    sources = result.get("knowledge_sources", [])

    if sources:

        for source in sources:

            print(f"- {source}")

    else:

        print("No knowledge sources available.")


def display_leads(leads):

    if not leads:

        print("\nNo leads found.")

        return

    print("\n" + "=" * 60)
    print("CUSTOMER LEADS")
    print("=" * 60)

    for lead in leads:

        print(f"\nLead ID: {lead.id}")
        print(f"Customer: {lead.customer_name}")
        print(f"Email: {lead.customer_email or 'Not provided'}")
        print(f"Requirement: {lead.customer_requirement}")
        print(f"Budget: {lead.budget}")
        print(f"Timeline: {lead.timeline}")
        print(f"Category: {lead.category}")
        print(f"Score: {lead.score}/100")
        print(f"Priority: {lead.priority}")
        print(f"Status: {lead.status}")
        print(f"Created: {lead.created_at}")

        print("-" * 60)


def search_lead():

    try:

        lead_id = int(
            input("\nEnter lead ID: ")
        )

    except ValueError:

        print("Invalid lead ID.")

        return

    lead = get_lead_by_id(lead_id)

    if lead is None:

        print("Lead not found.")

        return

    display_leads([lead])

    print("\nOriginal Enquiry:")
    print(lead.enquiry)

    print("\nReasoning:")
    print(lead.reasoning)

    print("\nSales Strategy:")
    print(lead.sales_strategy)

    print("\nFollow-up Draft:")
    print(lead.followup_message)


def filter_leads():

    category = input(
        "\nEnter category (Hot/Warm/Cold): "
    ).strip().capitalize()

    if category not in ["Hot", "Warm", "Cold"]:

        print("Invalid category.")

        return

    leads = get_leads_by_category(category)

    display_leads(leads)


def change_lead_status():

    try:

        lead_id = int(
            input("\nEnter lead ID: ")
        )

    except ValueError:

        print("Invalid lead ID.")

        return

    print("\nAvailable statuses:")
    print("New")
    print("Contacted")
    print("Qualified")
    print("Converted")
    print("Lost")

    new_status = input(
        "\nEnter new status: "
    ).strip().capitalize()

    success = update_lead_status(
        lead_id,
        new_status
    )

    if success:

        print("Lead status updated successfully.")

    else:

        print("Lead not found.")


def main():

    print("=" * 60)
    print("AI-POWERED SALES & LEAD MANAGEMENT AGENT")
    print("=" * 60)

    print(f"Model: {GEMINI_MODEL}")
    print("Framework: LangChain + LangGraph")
    print("Database: PostgreSQL")
    print("ORM: SQLAlchemy")
    print("Driver: pg8000")

    while True:

        print("\nMAIN MENU")
        print("-" * 40)

        print("1. Process new customer lead")
        print("2. View all leads")
        print("3. Search lead by ID")
        print("4. Filter leads by category")
        print("5. Update lead status")
        print("6. Chat with AI Sales Assistant")
        print("7. Exit")

        choice = input(
            "\nSelect an option: "
        ).strip()

        try:

            if choice == "1":

                process_new_lead()

            elif choice == "2":

                display_leads(get_all_leads())

            elif choice == "3":

                search_lead()

            elif choice == "4":

                filter_leads()

            elif choice == "5":

                change_lead_status()

            elif choice == "6":

                chat_with_sales_assistant()

            elif choice == "7":

                print("Application closed.")

                break

            else:

                print("Invalid option.")

        except Exception as error:

            print(f"Operation failed: {error}")


def chat_with_sales_assistant():

    print("\n" + "=" * 60)
    print("AI SALES ASSISTANT")
    print("=" * 60)

    print("Ask questions about your customer leads.")
    print("Type 'back' to return to the main menu.")

    messages = []

    while True:

        question = input(
            "\nYou: "
        ).strip()

        if question.lower() in ["back", "exit", "quit"]:

            print("Returning to main menu.")

            break

        if not question:

            continue

        try:

            result = sales_assistant.invoke(
                {
                    "messages": messages + [
                        HumanMessage(content=question)
                    ]
                },
                config={
                    "recursion_limit": 20
                }
            )

            messages = result["messages"]

            final_response = messages[-1]

            print(
                f"\nAssistant: {final_response.text}"
            )

        except Exception as error:

            print(f"Assistant error: {error}")

if __name__ == "__main__":
    main()
