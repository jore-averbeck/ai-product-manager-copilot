from enum import Enum


class DocumentType(str, Enum):
    RESEARCH = "research"
    PRD = "prd"
    FEEDBACK = "feedback"
    BUG = "bug"
    MEETING = "meeting"
    PM_QUESTIONS = "pm_questions"
    USER_STORIES = "user_stories"
    UNKNOWN = "unknown"