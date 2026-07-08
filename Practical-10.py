resume = input("Paste resume text here: ").lower()

if "he" in resume or "she" in resume or "male" in resume or "female" in resume:
    print("Potential Gender Bias Detected in Resume.")
else:
    print("No gender bias detected.")