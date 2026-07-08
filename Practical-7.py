fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")

if fever == "yes" and cough == "yes":
    print("Diagnosis: You may have Flu.")
elif fever == "yes":
    print("Diagnosis: You may have Viral Infection.")
elif cough == "yes":
    print("Diagnosis: You may have Common Cold.")
else:
    print("Diagnosis: You are Healthy.")
