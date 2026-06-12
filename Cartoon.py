# Cartoon Matrix Generator 📺

print("--- Welcome to the Cartoon Club ---")
naam = input("Aapka naam kya hai? 👤 ")
cartoon = input(f"Hi {naam}! Aapka har waqt ka favourite cartoon kaunsa hai? 🦸‍♂️: ")

# Alag-alag cartoons ke liye fun answers
if "shinchan" in cartoon.lower():
    print(f"\nOh teri! {naam}, aapko bhi Shinchan pasand hai? 😂")
    print("Action Kamen ki kasam, aapka taste ekdum 'buraa na maano, Shimba' jaisa hai!")

elif "doraemon" in cartoon.lower():
    print(f"\nArre waah {naam}! Doraemon!")
    print("Kaash hamare paas bhi ek 'Anywhere Door' ya 'Bamboo Copter' hota, haina? 🚪🚁")

elif "tom and jerry" in cartoon.lower() or "tom n jerry" in cartoon.lower():
    print(f"\nClassic choice {naam}! Tom and Jerry toh legendary hai. 🐭🐱")
    print("Zindagi mein chahe jitna jhagda ho, dosti inki tarah gehri honi chahiye!")

elif "oggy" in cartoon.lower():
    print(f"\nZabaan sambhaal ke! Oggy and the Cockroaches! 🪳🐱")
    print("Lalala lala... un teeno cockroaches ne Oggy ki naak mein dum kar rakha hai!")

else:
    # Agar koi aur cartoon likha toh yeh chalega
    print(f"\nWoah! {cartoon} toh sach mein bahut badhiya cartoon hai, {naam}! 🔥")
    print("Iska ek episode toh abhi dekhna banta hai!")
