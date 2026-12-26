# Signup Automation Using Playwright

## About the Project

This project automates the signup process of """https://authorized-partner.vercel.app/""" 
webapp using Python and Playwright(Codegen).

The script fills in the signup details which handles the email OTP verification and  completes the agency and business information uploading documents and submits the registration form.

## Tools & Technologies

- **Language:** Python
- **Automation Framework:** Playwright
- **Browser:** Chromium
- **Environment:** Python Virtual Environment (`.venv`)
- **Configuration:** `.env` file for storing signup credentials

## How I Worked on It

I initially used Playwright's Codegen to generate some basic automation scripts. This gave me a starting point and helped me understand the website's elements and locators. 
After that honestly I used AI assistance to improve the code and organise the steps, fix issues and make the script cleaner.
'''
Please see my findings weher i have taken the notes of work that i have done during the testing.
'''

For email OTP verification I canot complete full email automation within the available time but i implemented manual OTP input through the terminal. Once the OTP is entered the remaining verification process continues automatically.

## Setup & Execution

1. Clone the repo
git clone https://github.com/WHF2178/SignUP_Automation.git 


2. Create virtual env and activate
python -m venv .venv
.venv\Scripts\activate


3.Install dependencies**

pip install playwright python-dotenv
playwright install chromium


4. Configure environment variables

Create a `.env` file in the project folder and add the required signup details.

Refer to `.env.example` for the variable names.


5. Add test documents**

Place the required sample files inside the `documents/` folder:

- `sample.pdf`
- `sample.docx`
- `sample.png`


6. Run the script ''violia''

```
python signupAutomationScript.py
```

Enter the OTP in the terminal when prompted.


## Test cases

The personal details, password, and agency information are stored in the local `.env` file and are not included in this repository.


## Notes
- OTP verification requires manual input.
- Screenshots are saved in the `reports/` folder.

