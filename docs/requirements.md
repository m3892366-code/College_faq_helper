# Requirements

## R1 – Question Input
The student must be able to type a question on the web page.

**Pass Test:** Enter a question and submit it. Does the app accept the question? YES/NO.

## R2 – FAQ-Based Answer
The app must provide answers using only the approved college FAQ.

**Pass Test:** Ask a question available in the FAQ. Does the app provide the correct answer from the FAQ? YES/NO.

## R3 – Unknown Question
The app must not invent answers when the FAQ does not contain the information.

**Pass Test:** Ask a question not available in the FAQ. Does the app clearly say it does not know the answer? YES/NO.

## R4 – Response Time and Accuracy
The app should provide answers within 10 seconds and correctly identify the FAQ section for at least 8 out of 10 test questions.

**Pass Test:** Test 10 questions. Does the app respond within 10 seconds and identify the correct FAQ section for at least 8 questions? YES/NO.

## R5 – Privacy and Security
The app must not collect personal data or expose secret API keys.

**Pass Test:** Check the app and repository. Are personal data collection and exposed API keys absent? YES/NO.

## R6 – Free Tools and Scope
The app must use free tools and must not include login, student records, fee payment, voice or regional language features in this version.

**Pass Test:** Does the project use free tools and exclude all the listed features? YES/NO.

---

# User Stories

1. As a student, I want to type my college-related question so that I can get information without visiting the office.

2. As a student, I want to receive answers from the approved college FAQ so that I can trust the information.

3. As office staff, I want the app to avoid inventing college rules so that students receive correct information.

---

# Assumptions

1. The college will provide an approved FAQ document.
2. The FAQ contains answers to common student questions.
3. The web application can access the approved FAQ.
4. The 10-second response time is measured under normal operating conditions.