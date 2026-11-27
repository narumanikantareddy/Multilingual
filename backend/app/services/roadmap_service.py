




# from datetime import datetime


# def build_admission_roadmap(
#     *,
#     academic_record=None,
#     recommendations=None,
#     scholarships=None,
#     admission_events=None,
# ):
#     """
#     Build a personalized admission roadmap from the
#     student's current admission information.

#     This is the first version of the roadmap engine.
#     It does not modify the existing recommendation or
#     eligibility engines.
#     """

#     recommendations = recommendations or []

#     # Keep track of whether scholarship checking was
#     # actually performed before converting None to [].
#     scholarship_data_provided = scholarships is not None

#     scholarships = scholarships or []
#     admission_events = admission_events or []

#     # -------------------------------------------------
#     # Determine current progress
#     # -------------------------------------------------

#     profile_complete = academic_record is not None

#     eligibility_complete = bool(recommendations) and any(
#         item.get("eligibility", {}).get("eligible", False)
#         for item in recommendations
#     )

#     course_selected = bool(recommendations)

#     college_shortlist_complete = len(recommendations) > 0

#     scholarship_checked = scholarship_data_provided

#     documents_complete = False

#     application_complete = False

#     counselling_complete = False

#     # -------------------------------------------------
#     # Build roadmap steps
#     # -------------------------------------------------

#     steps = [
#         {
#             "step": 1,
#             "title": "Profile creation",
#             "status": (
#                 "completed"
#                 if profile_complete
#                 else "current"
#             ),
#             "description": (
#                 "Your academic and preference information "
#                 "has been provided."
#                 if profile_complete
#                 else "Provide your academic and preference information."
#             ),
#         },
#         {
#             "step": 2,
#             "title": "Eligibility verification",
#             "status": (
#                 "completed"
#                 if eligibility_complete
#                 else "current"
#                 if profile_complete
#                 else "pending"
#             ),
#             "description": (
#                 "Your eligibility has been checked against "
#                 "the available admission rules."
#                 if eligibility_complete
#                 else "Eligibility verification is waiting for your profile."
#             ),
#         },
#         {
#             "step": 3,
#             "title": "Course selection",
#             "status": (
#                 "completed"
#                 if course_selected
#                 else "current"
#                 if eligibility_complete
#                 else "pending"
#             ),
#             "description": (
#                 "Suitable courses have been identified."
#                 if course_selected
#                 else "Review suitable courses."
#             ),
#         },
#         {
#             "step": 4,
#             "title": "College shortlist",
#             "status": (
#                 "completed"
#                 if college_shortlist_complete
#                 else "current"
#                 if course_selected
#                 else "pending"
#             ),
#             "description": (
#                 f"{len(recommendations)} suitable college option(s) "
#                 "are available."
#                 if college_shortlist_complete
#                 else "Generate your college shortlist."
#             ),
#         },
#         {
#             "step": 5,
#             "title": "Scholarship check",
#             "status": (
#                 "completed"
#                 if scholarship_checked
#                 else "current"
#                 if college_shortlist_complete
#                 else "pending"
#             ),
#             "description": (
#                 f"{len(scholarships)} matching scholarship option(s) "
#                 "were identified."
#                 if scholarship_checked
#                 else "Check available scholarship opportunities."
#             ),
#         },
#         {
#             "step": 6,
#             "title": "Document preparation",
#             "status": (
#                 "completed"
#                 if documents_complete
#                 else "current"
#                 if scholarship_checked
#                 else "pending"
#             ),
#             "description": (
#                 "Required admission documents are ready."
#                 if documents_complete
#                 else "Prepare the documents required for admission."
#             ),
#         },
#         {
#             "step": 7,
#             "title": "Application submission",
#             "status": (
#                 "completed"
#                 if application_complete
#                 else "current"
#                 if documents_complete
#                 else "pending"
#             ),
#             "description": (
#                 "Application submission has been completed."
#                 if application_complete
#                 else "Submit the application before the relevant deadline."
#             ),
#         },
#         {
#             "step": 8,
#             "title": "Counselling preparation",
#             "status": (
#                 "completed"
#                 if counselling_complete
#                 else "current"
#                 if application_complete
#                 else "pending"
#             ),
#             "description": (
#                 "You are ready for counselling."
#                 if counselling_complete
#                 else "Prepare for counselling and choice filling."
#             ),
#         },
#     ]

#     # -------------------------------------------------
#     # Ensure only one step is marked as current
#     # -------------------------------------------------

#     current_found = False

#     for step in steps:
#         if step["status"] == "current":
#             if current_found:
#                 step["status"] = "pending"
#             else:
#                 current_found = True

#     # -------------------------------------------------
#     # Determine next action
#     # -------------------------------------------------

#     next_action = "Your admission roadmap is complete."

#     for step in steps:
#         if step["status"] == "current":
#             next_action = step["description"]
#             break

#     # -------------------------------------------------
#     # Find upcoming application deadline
#     # -------------------------------------------------

#     application_deadlines = [
#         event
#         for event in admission_events
#         if event.event_type == "Application Deadline"
#         and event.end_date is not None
#     ]

#     if application_deadlines:
#         nearest_deadline = min(
#             application_deadlines,
#             key=lambda event: event.end_date,
#         )

#         deadline_text = nearest_deadline.end_date.strftime(
#             "%d %B %Y"
#         )

#         next_action = (
#             f"{next_action} "
#             f"Upcoming application deadline: {deadline_text}."
#         )

#     # -------------------------------------------------
#     # Prepare admission event data
#     # -------------------------------------------------

#     event_data = [
#         {
#             "id": event.id,
#             "college_id": event.college_id,
#             "program_id": event.program_id,
#             "event_type": event.event_type,
#             "academic_year": event.academic_year,
#             "start_date": (
#                 event.start_date.isoformat()
#                 if event.start_date
#                 else None
#             ),
#             "end_date": (
#                 event.end_date.isoformat()
#                 if event.end_date
#                 else None
#             ),
#             "description": event.description,
#             "source_document": event.source_document,
#         }
#         for event in admission_events
#     ]

#     # -------------------------------------------------
#     # Return roadmap
#     # -------------------------------------------------

#     return {
#         "generated_at": datetime.utcnow().isoformat(),
#         "steps": steps,
#         "next_action": next_action,
#         "admission_events": event_data,
#         "summary": {
#             "total_steps": len(steps),
#             "completed_steps": sum(
#                 1
#                 for step in steps
#                 if step["status"] == "completed"
#             ),
#             "current_step": next(
#                 (
#                     step["step"]
#                     for step in steps
#                     if step["status"] == "current"
#                 ),
#                 None,
#             ),
#         },
#     }



from datetime import datetime


def build_admission_roadmap(
    *,
    academic_record=None,
    recommendations=None,
    scholarships=None,
    admission_events=None,
):
    """
    Build a personalized admission roadmap from the
    student's current admission information.

    This roadmap uses the existing recommendation and
    eligibility engines without modifying them.
    """

    recommendations = recommendations or []

    # Track whether scholarship checking was performed
    # before converting None into an empty list.
    scholarship_data_provided = scholarships is not None

    scholarships = scholarships or []
    admission_events = admission_events or []

    # -------------------------------------------------
    # Determine current progress
    # -------------------------------------------------

    profile_complete = academic_record is not None

    eligibility_complete = bool(recommendations) and any(
        item.get("eligibility", {}).get("eligible", False)
        for item in recommendations
    )

    course_selected = bool(recommendations)

    college_shortlist_complete = len(recommendations) > 0

    scholarship_checked = scholarship_data_provided

    documents_complete = False
    application_complete = False
    counselling_complete = False

    # -------------------------------------------------
    # Build roadmap steps
    # -------------------------------------------------

    steps = [
        {
            "step": 1,
            "title": "Profile creation",
            "status": (
                "completed"
                if profile_complete
                else "current"
            ),
            "description": (
                "Your academic and preference information "
                "has been provided."
                if profile_complete
                else "Provide your academic and preference information."
            ),
        },
        {
            "step": 2,
            "title": "Eligibility verification",
            "status": (
                "completed"
                if eligibility_complete
                else "current"
                if profile_complete
                else "pending"
            ),
            "description": (
                "Your eligibility has been checked against "
                "the available admission rules."
                if eligibility_complete
                else "Eligibility verification is waiting for your profile."
            ),
        },
        {
            "step": 3,
            "title": "Course selection",
            "status": (
                "completed"
                if course_selected
                else "current"
                if eligibility_complete
                else "pending"
            ),
            "description": (
                "Suitable courses have been identified."
                if course_selected
                else "Review suitable courses."
            ),
        },
        {
            "step": 4,
            "title": "College shortlist",
            "status": (
                "completed"
                if college_shortlist_complete
                else "current"
                if course_selected
                else "pending"
            ),
            "description": (
                f"{len(recommendations)} suitable college option(s) "
                "are available."
                if college_shortlist_complete
                else "Generate your college shortlist."
            ),
        },
        {
            "step": 5,
            "title": "Scholarship check",
            "status": (
                "completed"
                if scholarship_checked
                else "current"
                if college_shortlist_complete
                else "pending"
            ),
            "description": (
                f"{len(scholarships)} matching scholarship option(s) "
                "were identified."
                if scholarship_checked
                else "Check available scholarship opportunities."
            ),
        },
        {
            "step": 6,
            "title": "Document preparation",
            "status": (
                "completed"
                if documents_complete
                else "current"
                if scholarship_checked
                else "pending"
            ),
            "description": (
                "Required admission documents are ready."
                if documents_complete
                else "Prepare the documents required for admission."
            ),
        },
        {
            "step": 7,
            "title": "Application submission",
            "status": (
                "completed"
                if application_complete
                else "current"
                if documents_complete
                else "pending"
            ),
            "description": (
                "Application submission has been completed."
                if application_complete
                else "Submit the application before the relevant deadline."
            ),
        },
        {
            "step": 8,
            "title": "Counselling preparation",
            "status": (
                "completed"
                if counselling_complete
                else "current"
                if application_complete
                else "pending"
            ),
            "description": (
                "You are ready for counselling."
                if counselling_complete
                else "Prepare for counselling and choice filling."
            ),
        },
    ]

    # -------------------------------------------------
    # Ensure only one step is marked as current
    # -------------------------------------------------

    current_found = False

    for step in steps:
        if step["status"] == "current":
            if current_found:
                step["status"] = "pending"
            else:
                current_found = True

    # -------------------------------------------------
    # Determine next action from current roadmap step
    # -------------------------------------------------

    next_action = "Your admission roadmap is complete."

    for step in steps:
        if step["status"] == "current":
            next_action = step["description"]
            break

    # -------------------------------------------------
    # Find the nearest upcoming application deadline
    # -------------------------------------------------

    now = datetime.now()

    def comparable_datetime(value):
        """Convert a date to a comparable local-naive datetime."""
        if value.tzinfo is not None:
            return value.replace(tzinfo=None)
        return value

    application_deadlines = [
        event
        for event in admission_events
        if event.event_type == "Application Deadline"
        and event.end_date is not None
        and comparable_datetime(event.end_date) >= now
    ]

    if application_deadlines:
        nearest_deadline = min(
            application_deadlines,
            key=lambda event: comparable_datetime(event.end_date),
        )

        deadline_text = nearest_deadline.end_date.strftime(
            "%d %B %Y"
        )

        next_action = (
            f"{next_action} "
            f"Upcoming application deadline: {deadline_text}."
        )
    else:
        next_action = (
            f"{next_action} "
            "No upcoming application deadline is currently available. "
            "Check the official admission website for updated dates."
        )

    # -------------------------------------------------
    # Prepare admission event data
    # -------------------------------------------------

    event_data = [
        {
            "id": event.id,
            "college_id": event.college_id,
            "program_id": event.program_id,
            "event_type": event.event_type,
            "academic_year": event.academic_year,
            "start_date": (
                event.start_date.isoformat()
                if event.start_date
                else None
            ),
            "end_date": (
                event.end_date.isoformat()
                if event.end_date
                else None
            ),
            "description": event.description,
            "source_document": event.source_document,
        }
        for event in admission_events
    ]

    # -------------------------------------------------
    # Return roadmap
    # -------------------------------------------------

    return {
        "generated_at": datetime.utcnow().isoformat(),
        "steps": steps,
        "next_action": next_action,
        "admission_events": event_data,
        "summary": {
            "total_steps": len(steps),
            "completed_steps": sum(
                1
                for step in steps
                if step["status"] == "completed"
            ),
            "current_step": next(
                (
                    step["step"]
                    for step in steps
                    if step["status"] == "current"
                ),
                None,
            ),
        },
    }
