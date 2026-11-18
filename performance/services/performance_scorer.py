def calculate_performance(
    task_score,
    attendance_score,
    punctuality_score,
    working_hours_score
):

    total_score = (
        task_score * 0.40 +
        attendance_score * 0.30 +
        punctuality_score * 0.20 +
        working_hours_score * 0.10
    )

    if total_score >= 80:
        status = "green"

    elif total_score >= 60:
        status = "yellow"

    else:
        status = "red"

    return {
        "total_score": round(total_score, 2),
        "status": status
    }