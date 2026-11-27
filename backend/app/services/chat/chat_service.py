# import re


# def detect_language(message: str) -> str:
#     """
#     Basic language detection for the first chatbot version.

#     English is the default.
#     Telugu and Hindi are detected using Unicode ranges.
#     """

#     if not message:
#         return "English"

#     # Telugu Unicode range
#     if re.search(r"[\u0C00-\u0C7F]", message):
#         return "Telugu"

#     # Devanagari Unicode range
#     if re.search(r"[\u0900-\u097F]", message):
#         return "Hindi"

#     return "English"


# def detect_intent(message: str) -> str:
#     """
#     Detect the basic purpose of the student's message.
#     """

#     text = message.lower()

#     if any(
#         word in text
#         for word in [
#             "scholarship",
#             "scholarships",
#             "scholar",
#         ]
#     ):
#         return "scholarship"

#     if any(
#         word in text
#         for word in [
#             "college",
#             "colleges",
#             "recommend",
#             "recommendation",
#             "admission",
#         ]
#     ):
#         return "recommendation"

#     if any(
#         word in text
#         for word in [
#             "eligible",
#             "eligibility",
#             "eligibile",
#         ]
#     ):
#         return "eligibility"

#     if any(
#         word in text
#         for word in [
#             "deadline",
#             "date",
#             "counselling",
#             "counseling",
#             "application",
#         ]
#     ):
#         return "admission_event"

#     return "general"


# def process_message(message: str) -> dict:
#     """
#     Process a student's message.

#     This is intentionally a lightweight first version.
#     The AI/NLP extraction layer will be added after
#     the API flow is verified.
#     """

#     language = detect_language(message)
#     intent = detect_intent(message)

#     return {
#         "message": message,
#         "language": language,
#         "intent": intent,
#         "status": "processed",
#     }

import re

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from backend.app.models import (
    College,
    Fee,
    Program,
    Scholarship,
)


# ============================================================
# LANGUAGE DETECTION
# ============================================================

def detect_language(message: str) -> str:
    """
    Detect Telugu, Hindi or English from the student's message.

    English is the default.
    """

    if not message:
        return "English"

    # Telugu Unicode range
    if re.search(r"[\u0C00-\u0C7F]", message):
        return "Telugu"

    # Hindi / Devanagari Unicode range
    if re.search(r"[\u0900-\u097F]", message):
        return "Hindi"

    return "English"


# ============================================================
# INTENT DETECTION
# ============================================================

def detect_intent(message: str) -> str:
    """
    Detect the student's main purpose.
    """

    text = message.lower().strip()

    if not text:
        return "general"

    # Scholarship
    if any(
        word in text
        for word in [
            "scholarship",
            "scholarships",
            "scholar",
            "financial aid",
            "fee waiver",
        ]
    ):
        return "scholarship"

    # Admission events / deadlines
    if any(
        word in text
        for word in [
            "deadline",
            "deadlines",
            "date",
            "dates",
            "counselling",
            "counseling",
            "application",
            "last date",
            "opening date",
        ]
    ):
        return "admission_event"

    # Eligibility
    if any(
        word in text
        for word in [
            "eligible",
            "eligibility",
            "eligibile",
            "qualification",
            "qualify",
            "requirements",
            "requirement",
        ]
    ):
        return "eligibility"

    # Recommendations / colleges / courses
    if any(
        word in text
        for word in [
            "college",
            "colleges",
            "recommend",
            "recommendation",
            "admission",
            "course",
            "courses",
            "program",
            "programs",
            "branch",
            "branches",
            "cse",
            "ece",
        ]
    ):
        return "recommendation"

    return "general"


# ============================================================
# HELPERS
# ============================================================

def _format_fee(amount):
    """
    Format a fee amount for display.
    """

    if amount is None:
        return "Fee information unavailable"

    try:
        return f"₹{float(amount):,.0f}"
    except (TypeError, ValueError):
        return "Fee information unavailable"


def _contains(text: str, values: list[str]) -> bool:
    """
    Check whether any keyword exists in text.
    """

    text = text.lower()

    return any(value.lower() in text for value in values)


# ============================================================
# DATABASE QUERIES
# ============================================================

def get_programs(db: Session):
    """
    Get available programs with their colleges and fees.
    """

    result = db.execute(
        select(Program)
        .options(
            joinedload(Program.college),
            joinedload(Program.fees),
        )
    )

    return result.unique().scalars().all()


def get_scholarships(db: Session):
    """
    Get available scholarships.
    """

    result = db.execute(
        select(Scholarship)
    )

    return result.scalars().all()


# ============================================================
# RESPONSE BUILDERS
# ============================================================

def build_recommendation_response(
    message: str,
    language: str,
    db: Session,
) -> dict:
    """
    Build a response using programs stored in PostgreSQL.
    """

    programs = get_programs(db)

    if not programs:

        responses = {
            "English": (
                "I could not find any programs in the database yet."
            ),
            "Telugu": (
                "డేటాబేస్‌లో ప్రస్తుతం ఎటువంటి కోర్సులు కనుగొనబడలేదు."
            ),
            "Hindi": (
                "मुझे डेटाबेस में अभी कोई कार्यक्रम नहीं मिला।"
            ),
        }

        return {
            "answer": responses[language],
            "data": [],
        }

    text = message.lower()

    # Try to filter by branch when mentioned
    filtered_programs = []

    for program in programs:

        branch = (
            getattr(program, "branch", None) or ""
        ).lower()

        name = (
            getattr(program, "name", None) or ""
        ).lower()

        if branch and branch in text:
            filtered_programs.append(program)

        elif name and any(
            word in text
            for word in name.split()
            if len(word) > 2
        ):
            filtered_programs.append(program)

    # If nothing matched, show available programs
    if not filtered_programs:
        filtered_programs = programs

    filtered_programs = filtered_programs[:10]

    data = []

    for program in filtered_programs:

        college = getattr(program, "college", None)

        college_name = (
            getattr(college, "name", None)
            if college
            else None
        )

        city = (
            getattr(college, "city", None)
            if college
            else None
        )

        branch = getattr(program, "branch", None)
        degree = getattr(program, "degree", None)
        name = getattr(program, "name", None)

        fee_amount = None

        fees = getattr(program, "fees", None)

        if fees:
            first_fee = fees[0]
            fee_amount = getattr(
                first_fee,
                "amount",
                None,
            )

        data.append(
            {
                "program_id": program.id,
                "program_name": name,
                "degree": degree,
                "branch": branch,
                "college_name": college_name,
                "city": city,
                "fee": fee_amount,
            }
        )

    # --------------------------------------------------------
    # English
    # --------------------------------------------------------

    if language == "English":

        answer = "Here are some admission options I found:\n\n"

        for item in data:

            answer += (
                f"• {item['program_name'] or 'Program'}"
            )

            if item["college_name"]:
                answer += (
                    f" at {item['college_name']}"
                )

            if item["branch"]:
                answer += (
                    f" ({item['branch']})"
                )

            if item["fee"] is not None:
                answer += (
                    f" — Fee: {_format_fee(item['fee'])}"
                )

            answer += "\n"

        answer += (
            "\nYou can also use the Student Information form "
            "above to get personalized recommendations."
        )

    # --------------------------------------------------------
    # Telugu
    # --------------------------------------------------------

    elif language == "Telugu":

        answer = (
            "మీ ప్రశ్నకు సరిపోయే కొన్ని ప్రవేశ అవకాశాలు ఇవి:\n\n"
        )

        for item in data:

            answer += (
                f"• {item['program_name'] or 'కోర్సు'}"
            )

            if item["college_name"]:
                answer += (
                    f" — {item['college_name']}"
                )

            if item["branch"]:
                answer += (
                    f" ({item['branch']})"
                )

            if item["fee"] is not None:
                answer += (
                    f" — ఫీజు: {_format_fee(item['fee'])}"
                )

            answer += "\n"

        answer += (
            "\nమీ విద్యా వివరాలను నమోదు చేస్తే "
            "మరింత వ్యక్తిగతమైన సిఫార్సులను పొందవచ్చు."
        )

    # --------------------------------------------------------
    # Hindi
    # --------------------------------------------------------

    else:

        answer = (
            "आपके प्रश्न के अनुसार मुझे ये प्रवेश विकल्प मिले:\n\n"
        )

        for item in data:

            answer += (
                f"• {item['program_name'] or 'कार्यक्रम'}"
            )

            if item["college_name"]:
                answer += (
                    f" — {item['college_name']}"
                )

            if item["branch"]:
                answer += (
                    f" ({item['branch']})"
                )

            if item["fee"] is not None:
                answer += (
                    f" — शुल्क: {_format_fee(item['fee'])}"
                )

            answer += "\n"

        answer += (
            "\nअपनी शैक्षणिक जानकारी दर्ज करके "
            "आप अधिक व्यक्तिगत सिफारिशें प्राप्त कर सकते हैं।"
        )

    return {
        "answer": answer,
        "data": data,
    }


def build_scholarship_response(
    language: str,
    db: Session,
) -> dict:
    """
    Return scholarship information from PostgreSQL.
    """

    scholarships = get_scholarships(db)

    if not scholarships:

        responses = {
            "English": "No scholarships are currently available in the database.",
            "Telugu": "డేటాబేస్‌లో ప్రస్తుతం స్కాలర్‌షిప్‌లు అందుబాటులో లేవు.",
            "Hindi": "डेटाबेस में अभी कोई छात्रवृत्ति उपलब्ध नहीं है.",
        }

        return {
            "answer": responses[language],
            "data": [],
        }

    scholarships = scholarships[:10]

    data = []

    for scholarship in scholarships:

        data.append(
            {
                "id": getattr(scholarship, "id", None),
                "name": getattr(scholarship, "name", None),
                "provider": getattr(
                    scholarship,
                    "provider",
                    None,
                ),
                "description": getattr(
                    scholarship,
                    "description",
                    None,
                ),
                "application_deadline": getattr(
                    scholarship,
                    "application_deadline",
                    None,
                ),
                "website": getattr(
                    scholarship,
                    "website",
                    None,
                ),
            }
        )

    if language == "English":

        answer = (
            "Here are the scholarships currently available:\n\n"
        )

        for item in data:

            answer += (
                f"• {item['name'] or 'Scholarship'}"
            )

            if item["provider"]:
                answer += (
                    f" — Provider: {item['provider']}"
                )

            if item["description"]:
                answer += (
                    f"\n  {item['description']}"
                )

            answer += "\n"

    elif language == "Telugu":

        answer = (
            "ప్రస్తుతం అందుబాటులో ఉన్న స్కాలర్‌షిప్‌లు:\n\n"
        )

        for item in data:

            answer += (
                f"• {item['name'] or 'స్కాలర్‌షిప్'}"
            )

            if item["provider"]:
                answer += (
                    f" — అందించేది: {item['provider']}"
                )

            if item["description"]:
                answer += (
                    f"\n  {item['description']}"
                )

            answer += "\n"

    else:

        answer = (
            "वर्तमान में उपलब्ध छात्रवृत्तियां:\n\n"
        )

        for item in data:

            answer += (
                f"• {item['name'] or 'छात्रवृत्ति'}"
            )

            if item["provider"]:
                answer += (
                    f" — प्रदाता: {item['provider']}"
                )

            if item["description"]:
                answer += (
                    f"\n  {item['description']}"
                )

            answer += "\n"

    return {
        "answer": answer,
        "data": data,
    }


def build_general_response(language: str) -> dict:
    """
    General chatbot response.
    """

    responses = {

        "English": (
            "Hello! I am your Multilingual Admission Navigator "
            "assistant. I can help you with colleges, programs, "
            "eligibility, scholarships and admission information. "
            "Try asking something like: "
            "\"Which CSE programs are available?\""
        ),

        "Telugu": (
            "నమస్కారం! నేను మీ బహుభాషా ప్రవేశ మార్గదర్శి "
            "సహాయకుడిని. కళాశాలలు, కోర్సులు, అర్హత, "
            "స్కాలర్‌షిప్‌లు మరియు ప్రవేశ సమాచారంలో నేను "
            "మీకు సహాయం చేయగలను. ఉదాహరణకు: "
            "\"CSE కోర్సులు ఏవి అందుబాటులో ఉన్నాయి?\" అని అడగండి."
        ),

        "Hindi": (
            "नमस्ते! मैं आपका बहुभाषी प्रवेश मार्गदर्शक "
            "सहायक हूं। मैं कॉलेज, कार्यक्रम, पात्रता, "
            "छात्रवृत्ति और प्रवेश संबंधी जानकारी में आपकी "
            "मदद कर सकता हूं। उदाहरण के लिए पूछें: "
            "\"CSE के कौन से कार्यक्रम उपलब्ध हैं?\""
        ),
    }

    return {
        "answer": responses[language],
        "data": [],
    }


# ============================================================
# MAIN CHAT PROCESSOR
# ============================================================

def process_message(
    message: str,
    db: Session,
) -> dict:
    """
    Main chatbot processing function.

    Detects language and intent, then retrieves
    relevant information from PostgreSQL.
    """

    language = detect_language(message)
    intent = detect_intent(message)

    if intent == "recommendation":

        result = build_recommendation_response(
            message=message,
            language=language,
            db=db,
        )

    elif intent == "scholarship":

        result = build_scholarship_response(
            language=language,
            db=db,
        )

    else:

        result = build_general_response(
            language=language,
        )

    return {
        "message": message,
        "language": language,
        "intent": intent,
        "status": "processed",
        "answer": result["answer"],
        "data": result["data"],
    }