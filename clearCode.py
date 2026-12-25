
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import Playwright, sync_playwright, expect


# ==================================================
# ENVIRONMENT CONFIGURATION
# ==================================================

project_dir = Path(__file__).resolve().parent

load_dotenv(project_dir / ".env")

# Personal information
FIRST_NAME = os.getenv("FIRST_NAME")
LAST_NAME = os.getenv("LAST_NAME")
EMAIL = os.getenv("EMAIL")
PHONE = os.getenv("PHONE")
PASSWORD = os.getenv("PASSWORD")

# Agency information
AGENCY_NAME = os.getenv("AGENCY_NAME")
AGENCY_ROLE = os.getenv("AGENCY_ROLE")
AGENCY_EMAIL = os.getenv("AGENCY_EMAIL")
AGENCY_WEBSITE = os.getenv("AGENCY_WEBSITE")
AGENCY_ADDRESS = os.getenv("AGENCY_ADDRESS")

# Validate required environment variables
required_variables = {
    "FIRST_NAME": FIRST_NAME,
    "LAST_NAME": LAST_NAME,
    "EMAIL": EMAIL,
    "PHONE": PHONE,
    "PASSWORD": PASSWORD,
    "AGENCY_NAME": AGENCY_NAME,
    "AGENCY_ROLE": AGENCY_ROLE,
    "AGENCY_EMAIL": AGENCY_EMAIL,
    "AGENCY_WEBSITE": AGENCY_WEBSITE,
    "AGENCY_ADDRESS": AGENCY_ADDRESS,
}

missing_variables = [
    name for name, value in required_variables.items() if not value
]

if missing_variables:
    raise EnvironmentError(
        f"Missing environment variables: {', '.join(missing_variables)}"
    )


# ==================================================
# MAIN AUTOMATION
# ==================================================

def run(playwright: Playwright) -> None:

    # File configuration
    documents_dir = project_dir / "documents"
    reports_dir = project_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    upload_files = [
        documents_dir / "sample.pdf",
        documents_dir / "sample.docx",
        documents_dir / "sample.png",
    ]

    missing_files = [
        file.name for file in upload_files if not file.is_file()
    ]

    if missing_files:
        raise FileNotFoundError(
            f"Missing upload files: {', '.join(missing_files)}"
        )

    upload_file_paths = [
        str(file.resolve()) for file in upload_files
    ]

    # Browser initialization
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:

        # ==================================================
        # STEP 1: OPEN WEBSITE
        # ==================================================

        page.goto(
            "https://authorized-partner.vercel.app/",
            wait_until="domcontentloaded",
        )

        page.get_by_role(
            "link", name="Get Started"
        ).get_by_role("button").click()

        page.get_by_role(
            "checkbox", name="I agree to the Terms of"
        ).check()

        page.get_by_role("button", name="Continue").click()

        print("[1/8] Website opened.")

        # ==================================================
        # STEP 2: PERSONAL INFORMATION
        # ==================================================

        page.get_by_role("textbox", name="First Name").fill(FIRST_NAME)
        page.get_by_role("textbox", name="Last Name").fill(LAST_NAME)
        page.get_by_role("textbox", name="Email Address").fill(EMAIL)
        page.get_by_role("textbox", name="Phone Number").fill(PHONE)

        page.locator('input[name="password"]').fill(PASSWORD)
        page.locator('input[name="confirmPassword"]').fill(PASSWORD)

        page.get_by_role("button", name="Next").click()

        print("[2/8] Personal information completed.")

        # ==================================================
        # STEP 3: EMAIL OTP VERIFICATION
        # ==================================================

        otp = input("Enter the 6-digit email OTP: ").strip()

        while not re.fullmatch(r"\d{6}", otp):
            otp = input("Invalid OTP. Enter a valid 6-digit OTP: ").strip()

        otp_field = page.get_by_role("textbox")

        expect(otp_field).to_be_visible(timeout=15000)
        otp_field.fill(otp)

        page.get_by_role("button", name="Verify Code").click()

        # Wait for Agency Details to appear
        agency_name = page.get_by_role(
            "textbox", name="Name", exact=True
        )

        expect(agency_name).to_be_visible(timeout=30000)

        print("[3/8] Email OTP verified.")

        # ==================================================
        # STEP 4: AGENCY DETAILS
        # ==================================================

        agency_name.fill(AGENCY_NAME)

        page.get_by_role(
            "textbox", name="Role in Agency"
        ).fill(AGENCY_ROLE)

        page.get_by_role(
            "textbox", name="Email Address"
        ).fill(AGENCY_EMAIL)

        page.get_by_role(
            "textbox", name="Website"
        ).fill(AGENCY_WEBSITE)

        page.get_by_role(
            "textbox", name="Address", exact=True
        ).fill(AGENCY_ADDRESS)

        # Select regions of operation
        region_dropdown = page.get_by_role("combobox").first

        expect(region_dropdown).to_be_visible(timeout=15000)
        region_dropdown.click()

        for country in [
            "Canada",
            "France",
            "Nepal",
            "United Kingdom",
            "Test",
        ]:
            option = page.get_by_text(country, exact=True)
            expect(option).to_be_visible(timeout=10000)
            option.click()

        page.keyboard.press("Escape")

        page.get_by_role("button", name="Next").click()

        print("[4/8] Agency details completed.")

        # ==================================================
        # STEP 5: AGENCY EXPERIENCE
        # ==================================================

        experience_field = page.get_by_role(
            "spinbutton",
            name="Number of Students Recruited Annually",
        )

        expect(experience_field).to_be_visible(timeout=30000)

        # Select years of experience
        experience_dropdown = page.get_by_role("combobox")

        expect(experience_dropdown).to_be_visible(timeout=15000)
        experience_dropdown.click()

        experience_option = page.get_by_role(
            "option", name="1 year", exact=True
        )

        expect(experience_option).to_be_visible(timeout=10000)
        experience_option.click()

        expect(experience_dropdown).to_contain_text("1 year")

        # Agency performance details
        experience_field.fill("10000")

        page.get_by_role(
            "textbox", name="Focus Area"
        ).fill("Kathmandu")

        page.get_by_role(
            "spinbutton", name="Success Metrics"
        ).fill("80")

        # Select agency services
        for service in [
            "Admission Applications",
            "Career Counseling",
            "Visa Processing",
            "Test Prepration",
        ]:
            page.get_by_role(
                "checkbox", name=service
            ).check()

        page.get_by_role("button", name="Next").click()

        print("[5/8] Agency experience completed.")

        # ==================================================
        # STEP 6: BUSINESS REGISTRATION DETAILS
        # ==================================================

        registration_field = page.get_by_role(
            "textbox", name="Business Registration Number"
        )

        expect(registration_field).to_be_visible(timeout=30000)
        registration_field.fill("11234567890")

        # Select preferred countries
        preferred_countries = page.get_by_role(
            "combobox", name="Preferred Countries"
        )

        expect(preferred_countries).to_be_visible(timeout=15000)
        preferred_countries.click()

        for country in [
            "Australia",
            "New Zealand",
            "India",
        ]:
            option = page.get_by_text(country, exact=True)
            expect(option).to_be_visible(timeout=10000)
            option.click()

        page.keyboard.press("Escape")

        # Select preferred institution types
        universities = page.get_by_role(
            "checkbox", name="Universities"
        )

        colleges = page.get_by_role(
            "checkbox", name="Colleges"
        )

        universities.check()
        colleges.check()

        # Certification Details are optional and intentionally skipped.

        print("[6/8] Business registration details completed.")

        # ==================================================
        # STEP 7: DOCUMENT UPLOAD
        # ==================================================

        file_inputs = page.locator('input[type="file"]')

        # Two upload sections should initially exist
        expect(file_inputs).to_have_count(2, timeout=10000)

        # Upload one file per section
        file_inputs.nth(0).set_input_files(upload_file_paths[0])
        file_inputs.nth(1).set_input_files(upload_file_paths[1])

        # Add a third upload section
        page.get_by_role(
            "button", name="Add Documents"
        ).click()

        expect(file_inputs).to_have_count(3, timeout=10000)

        file_inputs.nth(2).set_input_files(upload_file_paths[2])

        # Verify uploaded files
        for index, expected_file in enumerate(upload_files):

            actual_files = file_inputs.nth(index).evaluate(
                "(element) => Array.from(element.files).map(file => file.name)"
            )

            if actual_files != [expected_file.name]:
                raise RuntimeError(
                    f"Upload failed in section {index + 1}. "
                    f"Expected {expected_file.name}, got {actual_files}"
                )

        print("[7/8] All three documents uploaded and verified.")

        # ==================================================
        # STEP 8: SUBMIT REGISTRATION
        # ==================================================

        submit_button = page.get_by_role(
            "button", name="Submit", exact=True
        )

        expect(submit_button).to_be_visible(timeout=15000)
        expect(submit_button).to_be_enabled()

        submit_button.click()

        # Save the post-submission screenshot
        page.screenshot(
            path=str(reports_dir / "after_submission.png"),
            full_page=True,
        )

        print("[8/8] Registration submitted. Check the browser for confirmation.")

        input("Press ENTER to close the browser...")

    except Exception:
        # Save a screenshot if automation fails
        error_screenshot = reports_dir / "playwright_error.png"

        page.screenshot(
            path=str(error_screenshot),
            full_page=True,
        )

        print(f"Automation failed. Screenshot: {error_screenshot}")

        input("Press ENTER to close the browser...")

        raise

    finally:
        context.close()
        browser.close()


# ==================================================
# EXECUTION ENTRY POINT
# ==================================================

if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)
