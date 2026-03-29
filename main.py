# Medical Expert System (Intermediate)

def ask(symptom):
    ans = input(f"Do you have {symptom}? (yes/no): ").lower()
    return ans == "yes"


def diagnose():
    print("\n🩺 Medical Diagnosis System")
    print("Answer all questions with yes or no\n")

    # Collect symptoms
    symptoms = {
        "fever": ask("fever"),
        "cough": ask("cough"),
        "body_ache": ask("body ache"),
        "sneezing": ask("sneezing"),
        "runny_nose": ask("runny nose"),
        "sore_throat": ask("sore throat"),
        "headache": ask("headache"),
        "nausea": ask("nausea"),
        "light_sensitivity": ask("sensitivity to light"),
        "loss_taste_smell": ask("loss of taste or smell")
    }

    # Rules (Knowledge Base)
    if symptoms["fever"] and symptoms["cough"] and symptoms["body_ache"]:
        disease = "Flu "
    elif symptoms["sneezing"] and symptoms["runny_nose"] and symptoms["sore_throat"]:
        disease = "Common Cold "
    elif symptoms["headache"] and symptoms["nausea"] and symptoms["light_sensitivity"]:
        disease = "Migraine "
    elif symptoms["fever"] and symptoms["cough"] and symptoms["loss_taste_smell"]:
        disease = "COVID-19 "
    else:
        disease = "Unknown condition. Please consult a doctor."

    # Output
    print("\n🧾 RESULT:")
    print("You may have:", disease)


# Run program
diagnose()
