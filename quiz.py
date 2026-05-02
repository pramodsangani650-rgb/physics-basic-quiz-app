# Physics Quiz App using Python

score = 0

print("===================================")
print("      PHYSICS QUIZ APP")
print("===================================\n")

# Question 1
print("1. What is the SI unit of Force?")
print("a) Joule")
print("b) Newton")
print("c) Pascal")
print("d) Watt")

answer = input("Enter your answer: ").lower()

if answer == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is b) Newton\n")

# Question 2
print("2. Speed is defined as:")
print("a) Distance / Time")
print("b) Time / Distance")
print("c) Mass / Volume")
print("d) Force / Area")

answer = input("Enter your answer: ").lower()

if answer == "a":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is a) Distance / Time\n")

# Question 3
print("3. Who discovered Gravity?")
print("a) Einstein")
print("b) Newton")
print("c) Galileo")
print("d) Tesla")

answer = input("Enter your answer: ").lower()

if answer == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is b) Newton\n")

# Question 4
print("4. What is the formula of Kinetic Energy?")


print("KE = 1/2 mv^2")


print("a) mgh")
print("b) F = ma")
print("c) 1/2 mv^2")
print("d) P = VI")

answer = input("Enter your answer: ").lower()

if answer == "c":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is c) 1/2 mv^2\n")

# Question 5
print("5. Which device measures electric current?")
print("a) Voltmeter")
print("b) Ammeter")
print("c) Thermometer")
print("d) Barometer")

answer = input("Enter your answer: ").lower()

if answer == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! Correct answer is b) Ammeter\n")

# Final Score
print("===================================")
print("          QUIZ COMPLETED")
print("===================================")

print(f"Your Final Score is: {score}/5")

if score == 5:
    print("Excellent Performance!")
elif score >= 3:
    print("Good Job!")
else:
    print("Keep Practicing Physics!")