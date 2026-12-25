
from model.rag import create_vectorstore
from model.agent import ask_agent

def main():

    print("=" * 55)
    print("          FINANCIAL AI AGENT")
    print("=" * 55)

    print("\nInitializing AI Agent...")

    try:
        create_vectorstore()
        print("Financial knowledge base initialized.")

    except Exception as e:
        print("RAG initialization error:", e)

    print("\nFinancial AI Agent is ready!")
    print("Ask questions about stocks and financial reports.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Agent stopped. Thank you!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            print("\nAnalyzing your question...")

            answer = ask_agent(question)

            print("\nFinancial AI Agent:")
            print(answer)

        except Exception as e:

            print("\nError:", str(e))

if __name__ == "__main__":
    main()