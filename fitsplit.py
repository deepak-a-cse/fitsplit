"""FitSplit - generate a weekly gym training split.

Usage:
  python fitsplit.py --days 4 --goal muscle --level beginner
  python fitsplit.py --bmi 70 1.75
"""
import argparse

SPLITS = {
    3: [("Full Body A", ["Squat", "Bench Press", "Bent-over Row", "Plank"]),
        ("Full Body B", ["Deadlift", "Overhead Press", "Lat Pulldown", "Hanging Leg Raise"]),
        ("Full Body C", ["Leg Press", "Incline Dumbbell Press", "Seated Row", "Calf Raise"])],
    4: [("Upper Body", ["Bench Press", "Bent-over Row", "Overhead Press", "Lat Pulldown", "Biceps Curl"]),
        ("Lower Body", ["Squat", "Romanian Deadlift", "Leg Press", "Calf Raise"]),
        ("Upper Body 2", ["Incline Press", "Seated Row", "Lateral Raise", "Triceps Pushdown"]),
        ("Lower Body 2", ["Deadlift", "Lunges", "Leg Curl", "Plank"])],
    5: [("Chest + Triceps", ["Bench Press", "Incline Press", "Cable Fly", "Triceps Pushdown"]),
        ("Back + Biceps", ["Deadlift", "Lat Pulldown", "Seated Row", "Biceps Curl"]),
        ("Legs", ["Squat", "Leg Press", "Romanian Deadlift", "Calf Raise"]),
        ("Shoulders", ["Overhead Press", "Lateral Raise", "Rear Delt Fly", "Shrugs"]),
        ("Arms + Core", ["Barbell Curl", "Skull Crushers", "Hammer Curl", "Plank"])],
    6: [("Push A", ["Bench Press", "Overhead Press", "Incline Press", "Triceps Pushdown"]),
        ("Pull A", ["Deadlift", "Lat Pulldown", "Bent-over Row", "Biceps Curl"]),
        ("Legs A", ["Squat", "Leg Press", "Leg Curl", "Calf Raise"]),
        ("Push B", ["Incline Press", "Lateral Raise", "Cable Fly", "Overhead Extension"]),
        ("Pull B", ["Pull-ups", "Seated Row", "Face Pull", "Hammer Curl"]),
        ("Legs B", ["Romanian Deadlift", "Lunges", "Leg Extension", "Plank"])],
}
SCHEMES = {"muscle": "4 sets x 8-12 reps, 90s rest",
           "strength": "5 sets x 3-5 reps, 3 min rest",
           "fatloss": "3 sets x 12-15 reps, 45s rest + 15 min walk"}
LEVEL_NOTE = {"beginner": "Start light, learn form first. Add weight only when all reps feel clean.",
              "intermediate": "Add a small weight increase each week (progressive overload).",
              "advanced": "Track top sets and deload every 6-8 weeks."}

def bmi(weight_kg, height_m):
    value = weight_kg / (height_m ** 2)
    category = ("Underweight" if value < 18.5 else "Normal" if value < 25
                else "Overweight" if value < 30 else "Obese")
    return round(value, 1), category

def plan(days, goal, level):
    lines = [f"FitSplit plan: {days} days/week, goal={goal}, level={level}",
             f"Scheme: {SCHEMES[goal]}", LEVEL_NOTE[level], ""]
    for name, exercises in SPLITS[days]:
        lines.append(name)
        lines += [f"  - {e}" for e in exercises]
        lines.append("")
    lines.append("Rest days: sleep 7-8h, protein ~1.6g per kg bodyweight, water through the day.")
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description="FitSplit workout split generator")
    p.add_argument("--days", type=int, choices=[3, 4, 5, 6], default=4)
    p.add_argument("--goal", choices=list(SCHEMES), default="muscle")
    p.add_argument("--level", choices=list(LEVEL_NOTE), default="beginner")
    p.add_argument("--bmi", nargs=2, type=float, metavar=("KG", "M"))
    args = p.parse_args()
    if args.bmi:
        value, category = bmi(*args.bmi)
        print(f"BMI: {value} ({category})")
    else:
        print(plan(args.days, args.goal, args.level))

if __name__ == "__main__":
    main()
