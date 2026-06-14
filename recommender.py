# recommender.py

def analyze_student(scores):

    # ==========================
    # BASIC ANALYSIS
    # ==========================

    total = sum(scores.values())
    average = round(total / len(scores), 2)

    weak_subjects = []
    strong_subjects = []

    for subject, score in scores.items():

        if score < 60:
            weak_subjects.append(subject)

        if score >= 80:
            strong_subjects.append(subject)

    # ==========================
    # STUDENT LEVEL
    # ==========================

    if average >= 85:
        level = "Advanced"

    elif average >= 70:
        level = "Intermediate"

    else:
        level = "Beginner"

    # ==========================
    # ACHIEVEMENT BADGE
    # ==========================

    if average >= 90:
        badge = "🏆 Gold Scholar"

    elif average >= 75:
        badge = "🥈 Silver Achiever"

    else:
        badge = "🚀 Rising Learner"

    # ==========================
    # FUTURE SCORE PREDICTION
    # ==========================

    improvement = len(weak_subjects) * 3

    predicted_score = min(
        100,
        round(average + 10 + improvement, 2)
    )

    # ==========================
    # KNOWLEDGE GAP DETECTION
    # ==========================

    knowledge_gaps = {}

    for subject in weak_subjects:

        if subject == "Math":

            knowledge_gaps[subject] = [
                "Algebra",
                "Geometry",
                "Trigonometry",
                "Percentages"
            ]

        elif subject == "Science":

            knowledge_gaps[subject] = [
                "Scientific Reasoning",
                "Experiments",
                "Applications"
            ]

        elif subject == "English":

            knowledge_gaps[subject] = [
                "Grammar",
                "Vocabulary",
                "Reading Comprehension"
            ]

        elif subject == "Physics":

            knowledge_gaps[subject] = [
                "Motion",
                "Force",
                "Energy",
                "Numericals"
            ]

        elif subject == "Chemistry":

            knowledge_gaps[subject] = [
                "Chemical Reactions",
                "Periodic Table",
                "Equations"
            ]

        elif subject == "Computer Science":

            knowledge_gaps[subject] = [
                "Programming Logic",
                "Python Basics",
                "Data Structures"
            ]

    # ==========================
    # RECOMMENDATIONS
    # ==========================

    recommendations = []

    for subject in weak_subjects:

        recommendations.append(
            f"Focus on improving {subject}"
        )

    if len(recommendations) == 0:

        recommendations.append(
            "Excellent performance across all subjects."
        )

        recommendations.append(
            "Try advanced-level practice tests."
        )

    # ==========================
    # LEARNING ROADMAP
    # ==========================

    roadmap = []

    week = 1

    for subject in weak_subjects:

        roadmap.append(
            f"Week {week}: Improve {subject} Fundamentals"
        )

        week += 1

    roadmap.append(
        f"Week {week}: Revision & Practice Tests"
    )

    roadmap.append(
        f"Week {week + 1}: Full Mock Assessment"
    )

    # ==========================
    # RESOURCES
    # ==========================

    resources = []

    for subject in weak_subjects:

        if subject == "Math":
            resources.extend([
                "Algebra Fundamentals",
                "Geometry Essentials"
            ])

        elif subject == "Science":
            resources.extend([
                "Science Practice Workbook",
                "Interactive Science Simulations"
            ])

        elif subject == "English":
            resources.extend([
                "Grammar Mastery Guide",
                "Vocabulary Builder"
            ])

        elif subject == "Physics":
            resources.extend([
                "Physics Numericals Practice",
                "Motion & Energy Notes"
            ])

        elif subject == "Chemistry":
            resources.extend([
                "Periodic Table Guide",
                "Chemical Reactions Workbook"
            ])

        elif subject == "Computer Science":
            resources.extend([
                "Python Basics Course",
                "Programming Practice Problems"
            ])

    if not resources:
        resources.append(
            "Advanced Competitive Learning Resources"
        )

    # ==========================
    # CHART DATA
    # ==========================

    chart_labels = list(scores.keys())
    chart_scores = list(scores.values())

    # ==========================
    # RETURN RESULTS
    # ==========================

    return {

        "scores": scores,

        "average": average,

        "weak_subjects": weak_subjects,

        "strong_subjects": strong_subjects,

        "level": level,

        "badge": badge,

        "predicted_score": predicted_score,

        "knowledge_gaps": knowledge_gaps,

        "recommendations": recommendations,

        "roadmap": roadmap,

        "resources": resources,

        "chart_labels": chart_labels,

        "chart_scores": chart_scores
    }