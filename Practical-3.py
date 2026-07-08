states = {
    "Home": ["Bus Stop"],
    "Bus Stop": ["Home", "Station", "College"],
    "Station": ["Bus Stop"],
    "College": []
}

print("State-Space Representation of the Problem:")
for state in states:
    print(f"{state} → {states[state]}")
