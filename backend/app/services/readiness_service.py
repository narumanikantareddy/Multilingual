# # def calculate_admission_readiness(
# #     *,
# #     academic_record=None,
# #     recommendations=None,
# #     scholarships=None,
# #     admission_events=None,
# # ):
# #     """
# #     Calculate a personalized admission readiness score.

# #     The score is based only on information currently available
# #     to the admission navigator.
# #     """

# #     recommendations = recommendations or []
# #     scholarships = scholarships or []
# #     admission_events = admission_events or []

# #     score = 0

# #     factors = []

# #     # -------------------------------------------------
# #     # 1. Academic profile
# #     # -------------------------------------------------

# #     if academic_record is not None:
# #         score += 20

# #         factors.append({
# #             "factor": "Academic profile",
# #             "points": 20,
# #             "status": "completed",
# #             "description": (
# #                 "Academic qualification and percentage "
# #                 "information are available."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Academic profile",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "Academic qualification and percentage "
# #                 "information are required."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 2. Eligibility verification
# #     # -------------------------------------------------

# #     eligible_recommendations = [
# #         recommendation
# #         for recommendation in recommendations
# #         if recommendation.get("eligibility", {}).get(
# #             "eligible",
# #             False,
# #         )
# #     ]

# #     if eligible_recommendations:
# #         score += 20

# #         factors.append({
# #             "factor": "Eligibility verification",
# #             "points": 20,
# #             "status": "completed",
# #             "description": (
# #                 f"{len(eligible_recommendations)} eligible "
# #                 "course option(s) were identified."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Eligibility verification",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "No eligible course option has been identified yet."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 3. Course and college recommendations
# #     # -------------------------------------------------

# #     if recommendations:
# #         score += 15

# #         factors.append({
# #             "factor": "Course and college shortlist",
# #             "points": 15,
# #             "status": "completed",
# #             "description": (
# #                 f"{len(recommendations)} suitable "
# #                 "college/program option(s) are available."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Course and college shortlist",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "Generate suitable course and college recommendations."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 4. Scholarship check
# #     # -------------------------------------------------

# #     if scholarships:
# #         score += 10

# #         factors.append({
# #             "factor": "Scholarship check",
# #             "points": 10,
# #             "status": "completed",
# #             "description": (
# #                 f"{len(scholarships)} matching scholarship "
# #                 "option(s) were identified."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Scholarship check",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "No matching scholarship information is currently available."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 5. Fee planning
# #     # -------------------------------------------------

# #     recommendations_with_fees = [
# #         recommendation
# #         for recommendation in recommendations
# #         if recommendation.get("fee") is not None
# #     ]

# #     if recommendations_with_fees:
# #         score += 10

# #         factors.append({
# #             "factor": "Fee planning",
# #             "points": 10,
# #             "status": "completed",
# #             "description": (
# #                 f"Fee information is available for "
# #                 f"{len(recommendations_with_fees)} recommended option(s)."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Fee planning",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "Fee information is not available for the recommendations."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 6. Application deadline
# #     # -------------------------------------------------

# #     application_deadlines = [
# #         event
# #         for event in admission_events
# #         if event.event_type == "Application Deadline"
# #         and event.end_date is not None
# #     ]

# #     if application_deadlines:
# #         score += 10

# #         nearest_deadline = min(
# #             application_deadlines,
# #             key=lambda event: event.end_date,
# #         )

# #         factors.append({
# #             "factor": "Application deadline",
# #             "points": 10,
# #             "status": "completed",
# #             "description": (
# #                 "An upcoming application deadline is available."
# #             ),
# #             "deadline": nearest_deadline.end_date.isoformat(),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Application deadline",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "No application deadline is currently available."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # 7. Admission events
# #     # -------------------------------------------------

# #     if admission_events:
# #         score += 5

# #         factors.append({
# #             "factor": "Admission events",
# #             "points": 5,
# #             "status": "completed",
# #             "description": (
# #                 f"{len(admission_events)} relevant admission "
# #                 "event(s) are available."
# #             ),
# #         })
# #     else:
# #         factors.append({
# #             "factor": "Admission events",
# #             "points": 0,
# #             "status": "pending",
# #             "description": (
# #                 "No relevant admission events are currently available."
# #             ),
# #         })

# #     # -------------------------------------------------
# #     # Determine readiness level
# #     # -------------------------------------------------

# #     if score >= 80:
# #         readiness_level = "High"
# #     elif score >= 60:
# #         readiness_level = "Moderate"
# #     elif score >= 40:
# #         readiness_level = "Developing"
# #     else:
# #         readiness_level = "Low"

# #     # -------------------------------------------------
# #     # Determine next priority
# #     # -------------------------------------------------

# #     next_priority = "Continue with your admission process."

# #     for factor in factors:
# #         if factor["status"] == "pending":
# #             next_priority = factor["description"]
# #             break

# #     return {
# #         "score": score,
# #         "max_score": 100,
# #         "readiness_level": readiness_level,
# #         "next_priority": next_priority,
# #         "factors": factors,
# #     }


# def calculate_admission_readiness(
#     *,
#     academic_record=None,
#     recommendations=None,
#     scholarships=None,
#     admission_events=None,
#     documents=None,
# ):
#     """
#     Calculate a personalized admission readiness score.

#     The score is based only on information currently available
#     to the admission navigator.
#     """

#     recommendations = recommendations or []
#     scholarships = scholarships or []
#     admission_events = admission_events or []
#     documents = documents or {}

#     score = 0

#     factors = []

#     # -------------------------------------------------
#     # 1. Academic profile
#     # -------------------------------------------------

#     if academic_record is not None:
#         score += 20

#         factors.append({
#             "factor": "Academic profile",
#             "points": 20,
#             "status": "completed",
#             "description": (
#                 "Academic qualification and percentage "
#                 "information are available."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Academic profile",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "Academic qualification and percentage "
#                 "information are required."
#             ),
#         })

#     # -------------------------------------------------
#     # 2. Eligibility verification
#     # -------------------------------------------------

#     eligible_recommendations = [
#         recommendation
#         for recommendation in recommendations
#         if recommendation.get("eligibility", {}).get(
#             "eligible",
#             False,
#         )
#     ]

#     if eligible_recommendations:
#         score += 20

#         factors.append({
#             "factor": "Eligibility verification",
#             "points": 20,
#             "status": "completed",
#             "description": (
#                 f"{len(eligible_recommendations)} eligible "
#                 "course option(s) were identified."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Eligibility verification",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "No eligible course option has been identified yet."
#             ),
#         })

#     # -------------------------------------------------
#     # 3. Course and college recommendations
#     # -------------------------------------------------

#     if recommendations:
#         score += 15

#         factors.append({
#             "factor": "Course and college shortlist",
#             "points": 15,
#             "status": "completed",
#             "description": (
#                 f"{len(recommendations)} suitable "
#                 "college/program option(s) are available."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Course and college shortlist",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "Generate suitable course and college recommendations."
#             ),
#         })

#     # -------------------------------------------------
#     # 4. Scholarship check
#     # -------------------------------------------------

#     if scholarships:
#         score += 10

#         factors.append({
#             "factor": "Scholarship check",
#             "points": 10,
#             "status": "completed",
#             "description": (
#                 f"{len(scholarships)} matching scholarship "
#                 "option(s) were identified."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Scholarship check",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "No matching scholarship information is currently available."
#             ),
#         })

#     # -------------------------------------------------
#     # 5. Fee planning
#     # -------------------------------------------------

#     recommendations_with_fees = [
#         recommendation
#         for recommendation in recommendations
#         if recommendation.get("fee") is not None
#     ]

#     if recommendations_with_fees:
#         score += 10

#         factors.append({
#             "factor": "Fee planning",
#             "points": 10,
#             "status": "completed",
#             "description": (
#                 f"Fee information is available for "
#                 f"{len(recommendations_with_fees)} recommended option(s)."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Fee planning",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "Fee information is not available for the recommendations."
#             ),
#         })

#     # -------------------------------------------------
#     # 6. Application deadline
#     # -------------------------------------------------

#     application_deadlines = [
#         event
#         for event in admission_events
#         if event.event_type == "Application Deadline"
#         and event.end_date is not None
#     ]

#     if application_deadlines:
#         score += 10

#         nearest_deadline = min(
#             application_deadlines,
#             key=lambda event: event.end_date,
#         )

#         factors.append({
#             "factor": "Application deadline",
#             "points": 10,
#             "status": "completed",
#             "description": (
#                 "An upcoming application deadline is available."
#             ),
#             "deadline": nearest_deadline.end_date.isoformat(),
#         })
#     else:
#         factors.append({
#             "factor": "Application deadline",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "No application deadline is currently available."
#             ),
#         })

#     # -------------------------------------------------
#     # 7. Admission events
#     # -------------------------------------------------

#     if admission_events:
#         score += 5

#         factors.append({
#             "factor": "Admission events",
#             "points": 5,
#             "status": "completed",
#             "description": (
#                 f"{len(admission_events)} relevant admission "
#                 "event(s) are available."
#             ),
#         })
#     else:
#         factors.append({
#             "factor": "Admission events",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 "No relevant admission events are currently available."
#             ),
#         })

#     # -------------------------------------------------
#     # 8. Document readiness
#     # -------------------------------------------------

#     document_items = documents.get("documents", [])

#     required_documents = [
#         document
#         for document in document_items
#         if document.get("required", False)
#     ]

#     completed_documents = [
#         document
#         for document in required_documents
#         if document.get("status", "").lower() == "completed"
#     ]

#     if required_documents and (
#         len(completed_documents) == len(required_documents)
#     ):
#         score += 10

#         factors.append({
#             "factor": "Document readiness",
#             "points": 10,
#             "status": "completed",
#             "description": (
#                 f"All {len(required_documents)} required "
#                 "admission document(s) are ready."
#             ),
#         })

#     else:
#         factors.append({
#             "factor": "Document readiness",
#             "points": 0,
#             "status": "pending",
#             "description": (
#                 f"{len(completed_documents)} of "
#                 f"{len(required_documents)} required "
#                 "admission document(s) are ready."
#             ),
#         })

#     # -------------------------------------------------
#     # Determine readiness level
#     # -------------------------------------------------

#     if score >= 80:
#         readiness_level = "High"
#     elif score >= 60:
#         readiness_level = "Moderate"
#     elif score >= 40:
#         readiness_level = "Developing"
#     else:
#         readiness_level = "Low"

#     # -------------------------------------------------
#     # Determine next priority
#     # -------------------------------------------------

#     next_priority = "Continue with your admission process."

#     for factor in factors:
#         if factor["status"] == "pending":
#             next_priority = factor["description"]
#             break

#     return {
#         "score": score,
#         "max_score": 100,
#         "readiness_level": readiness_level,
#         "next_priority": next_priority,
#         "factors": factors,
#     }



def calculate_admission_readiness(
    *,
    academic_record=None,
    recommendations=None,
    scholarships=None,
    admission_events=None,
    documents=None,
):
    """
    Calculate a personalized admission readiness score.

    The score is based on information currently available
    to the admission navigator.
    """

    recommendations = recommendations or []
    scholarships = scholarships or []
    admission_events = admission_events or []
    documents = documents or {}

    score = 0
    factors = []

    # -------------------------------------------------
    # 1. Academic profile
    # -------------------------------------------------

    if academic_record is not None:
        score += 20

        factors.append({
            "factor": "Academic profile",
            "points": 20,
            "status": "completed",
            "description": (
                "Academic qualification and percentage "
                "information are available."
            ),
        })
    else:
        factors.append({
            "factor": "Academic profile",
            "points": 0,
            "status": "pending",
            "description": (
                "Academic qualification and percentage "
                "information are required."
            ),
        })

    # -------------------------------------------------
    # 2. Eligibility verification
    # -------------------------------------------------

    eligible_recommendations = [
        recommendation
        for recommendation in recommendations
        if recommendation.get("eligibility", {}).get(
            "eligible",
            False,
        )
    ]

    if eligible_recommendations:
        score += 20

        factors.append({
            "factor": "Eligibility verification",
            "points": 20,
            "status": "completed",
            "description": (
                f"{len(eligible_recommendations)} eligible "
                "course option(s) were identified."
            ),
        })
    else:
        factors.append({
            "factor": "Eligibility verification",
            "points": 0,
            "status": "pending",
            "description": (
                "No eligible course option has been identified yet."
            ),
        })

    # -------------------------------------------------
    # 3. Course and college shortlist
    # -------------------------------------------------

    if recommendations:
        score += 15

        factors.append({
            "factor": "Course and college shortlist",
            "points": 15,
            "status": "completed",
            "description": (
                f"{len(recommendations)} suitable "
                "college/program option(s) are available."
            ),
        })
    else:
        factors.append({
            "factor": "Course and college shortlist",
            "points": 0,
            "status": "pending",
            "description": (
                "Generate suitable course and college recommendations."
            ),
        })

    # -------------------------------------------------
    # 4. Scholarship check
    # -------------------------------------------------

    if scholarships:
        score += 10

        factors.append({
            "factor": "Scholarship check",
            "points": 10,
            "status": "completed",
            "description": (
                f"{len(scholarships)} matching scholarship "
                "option(s) were identified."
            ),
        })
    else:
        factors.append({
            "factor": "Scholarship check",
            "points": 0,
            "status": "pending",
            "description": (
                "No matching scholarship information is "
                "currently available."
            ),
        })

    # -------------------------------------------------
    # 5. Fee planning
    # -------------------------------------------------

    recommendations_with_fees = [
        recommendation
        for recommendation in recommendations
        if recommendation.get("fee") is not None
    ]

    if recommendations_with_fees:
        score += 10

        factors.append({
            "factor": "Fee planning",
            "points": 10,
            "status": "completed",
            "description": (
                "Fee information is available for "
                f"{len(recommendations_with_fees)} recommended option(s)."
            ),
        })
    else:
        factors.append({
            "factor": "Fee planning",
            "points": 0,
            "status": "pending",
            "description": (
                "Fee information is not available for the recommendations."
            ),
        })

    # -------------------------------------------------
    # 6. Application deadline
    # -------------------------------------------------

    from datetime import datetime

    now = datetime.now()

    application_deadlines = [
        event
        for event in admission_events
        if (
            event.event_type == "Application Deadline"
            and event.end_date is not None
            and (
                event.end_date.replace(tzinfo=None)
                if event.end_date.tzinfo is not None
                else event.end_date
            ) >= now
        )
    ]

    if application_deadlines:
        nearest_deadline = min(
            application_deadlines,
            key=lambda event: event.end_date,
        )

        score += 10

        factors.append({
            "factor": "Application deadline",
            "points": 10,
            "status": "completed",
            "description": (
                "An upcoming application deadline is available."
            ),
            "deadline": nearest_deadline.end_date.isoformat(),
        })
    else:
        factors.append({
            "factor": "Application deadline",
            "points": 0,
            "status": "pending",
            "description": (
                "No upcoming application deadline is currently available."
            ),
        })

    # -------------------------------------------------
    # 7. Admission events
    # -------------------------------------------------

    if admission_events:
        score += 5

        factors.append({
            "factor": "Admission events",
            "points": 5,
            "status": "completed",
            "description": (
                f"{len(admission_events)} relevant admission "
                "event(s) are available."
            ),
        })
    else:
        factors.append({
            "factor": "Admission events",
            "points": 0,
            "status": "pending",
            "description": (
                "No relevant admission events are currently available."
            ),
        })

    # -------------------------------------------------
    # 8. Document readiness
    # -------------------------------------------------

    document_items = documents.get("documents", [])

    required_documents = [
        document
        for document in document_items
        if document.get("required", False)
    ]

    completed_documents = [
        document
        for document in required_documents
        if document.get("status", "").lower() == "completed"
    ]

    total_required = len(required_documents)
    total_completed = len(completed_documents)

    document_points = 0

    if total_required > 0:
        document_points = round(
            10 * total_completed / total_required
        )
        score += document_points

    if total_required > 0 and total_completed == total_required:
        document_status = "completed"
        document_description = (
            f"All {total_required} required admission "
            "document(s) are ready."
        )
    else:
        document_status = "pending"
        document_description = (
            f"{total_completed} of {total_required} required "
            "admission document(s) are ready."
        )

    factors.append({
        "factor": "Document readiness",
        "points": document_points,
        "status": document_status,
        "description": document_description,
    })

    # -------------------------------------------------
    # Determine readiness level
    # -------------------------------------------------

    if score >= 80:
        readiness_level = "High"
    elif score >= 60:
        readiness_level = "Moderate"
    elif score >= 40:
        readiness_level = "Developing"
    else:
        readiness_level = "Low"

    # -------------------------------------------------
    # Determine next priority
    # -------------------------------------------------

    next_priority = "Continue with your admission process."

    for factor in factors:
        if factor["status"] == "pending":
            next_priority = factor["description"]
            break

    return {
        "score": score,
        "max_score": 100,
        "readiness_level": readiness_level,
        "next_priority": next_priority,
        "factors": factors,
    }
