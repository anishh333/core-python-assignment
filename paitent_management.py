def search_by_disease(patients, disease):
    return [p["Name"] for p in patients if p["Disease"].lower() == disease.lower()]


if __name__ == "__main__":
    patients = []
    n = int(input("Enter number of patients: "))
    i=0
    for i in range(n):
        name = input("Enter patient name: ")
        age = int(input(f"Enter age of {name}: "))
        disease = input(f"Enter disease of {name}: ")
        patients.append({"Name": name, "Age": age, "Disease": disease})

    search_disease = input("Enter disease to search: ")
    result = search_by_disease(patients, search_disease)

    print(f"Patients with {search_disease}: {result}")
