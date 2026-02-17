from datetime import timedelta
import statistics

def generate_ai_suggestions(user, logs):
    """
    Generate personalized AI suggestions based on user profile and recent logs.
    Rule-based logic for MVP; can be extended with ML later.
    """
    suggestions = []

    # Weight loss goal
    if user.primary_goal == "weight_loss":
        avg_energy = statistics.mean([log.energy_level for log in logs]) if logs else 5
        if avg_energy < 4:
            suggestions.append(("exercise", "Try light workouts like yoga or walking to build consistency."))

    # Cycle regularity
    if user.primary_goal == "cycle_regular":
        suggestions.append(("sleep", "Maintain a consistent sleep schedule to support hormonal balance."))

    # Acne/hair
    if user.primary_goal == "acne_hair":
        suggestions.append(("diet", "Reduce processed sugar and dairy intake to improve skin health."))

    # Stress management
    avg_severity = statistics.mean([log.severity for log in logs]) if logs else 5
    if avg_severity >= 7 or any(log.severity >= 8 for log in logs):
        suggestions.append(("stress", "Your symptoms are severe. Consider relaxation techniques or consult a doctor."))

    # General fallback
    if not suggestions:
        suggestions.append(("general", "Keep tracking your symptoms daily for better insights."))

    return suggestions

