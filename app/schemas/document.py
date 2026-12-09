from enum import Enum

class DocumentTypes(str,Enum ):
    NEWS = "news"
    RESEARCH_PAPER = "research_paper"
    BOOK = "book"
    TECHNICAL_DOCUMENTATION = "technical_documentation"
    BUSINESS_REPORT = "business_report"
    LEGAL_DOCUMENT = "legal_document"
    FINANCIAL_REPORT = "financial_report"
    EDUCATIONAL = "educational"
    OTHER = "other"