from crewai import Task

from agents import financial_analyst


analysis_task = Task(
    description=(
        "Use the provided `document_text` and user `query`.\n"
        "Answer only from the supplied document content.\n"
        "If information is missing, explicitly say 'Not stated in document'.\n\n"
        "User query:\n{query}\n\n"
        "Document content:\n{document_text}"
    ),
    expected_output=(
        "Return a concise report with these sections:\n"
        "1) Executive Summary\n"
        "2) Key Financial Signals (with figures from the document)\n"
        "3) Risks and Uncertainties\n"
        "4) Investment View (Bull/Base/Bear)\n"
        "5) Data Gaps and Assumptions"
    ),
    agent=financial_analyst,
    async_execution=False,
)
