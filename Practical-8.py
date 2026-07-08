# Forward Reasoning
def forward_reasoning(symptoms):
    if "fever" in symptoms and "cough" in symptoms:
        return "flu"
    elif "fever" in symptoms:
        return "viral infection"
    else:
        return "no disease"

# Backward Reasoning
def backward_reasoning(disease):
    if disease == "flu":
        return ["fever", "cough"]
    elif disease == "viral infection":
        return ["fever"]
    else:
        return []

print("Forward Reasoning:", forward_reasoning(["fever", "cough"]))
print("Backward Reasoning for flu:", backward_reasoning("flu"))
