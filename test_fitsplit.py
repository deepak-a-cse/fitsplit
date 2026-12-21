from fitsplit import bmi, plan

def test_bmi():
    assert bmi(70, 1.75) == (22.9, "Normal")

def test_plan_has_all_days():
    text = plan(4, "muscle", "beginner")
    assert text.count("Upper Body") >= 1 and "Squat" in text
