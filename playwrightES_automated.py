import re
import subprocess
from playwright.sync_api import Playwright, sync_playwright, expect


def run_with_params(forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS Emergency Prescription automation with provided parameters.
    
    Args:
        forename: Patient's first name
        surname: Patient's last name
        gender: "Male" or "Female"
        dob_day: Day of birth (1-31)
        dob_month: Month of birth (1-12)
        dob_year: Year of birth (YYYY)
        age: Calculated age
        home_postcode: Home postcode
    """
    # Keep browser open for review - don't use 'with' statement
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False, args=["--start-minimized"])
    context = browser.new_context()
    page = context.new_page()
    
    # Minimize the browser window using Windows command
    import time
    time.sleep(1)  # Give browser time to start
    startupinfo = subprocess.STARTUPINFO()
    startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    subprocess.run(["powershell", "-Command", "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('%+{TAB}'); [System.Windows.Forms.Application]::DoEvents()"], startupinfo=startupinfo, creationflags=subprocess.CREATE_NO_WINDOW)
    
    try:
        # ==================== INITIAL NAVIGATION ====================
        page.goto("https://111.nhs.uk/emergency-prescription")
        page.locator("[data-test-id=\"start-triage-link\"]").click()
        page.locator("[data-test-id=\"i-have-none-of-these-link\"]").click()
        page.locator("[data-test-id=\"informant-type-self-label\"]").click()
        page.locator("[data-test-id=\"Informant_Self\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== POSTCODE (Current) ====================
        page.locator("[data-test-id=\"postcode-input\"]").click()
        page.locator("[data-test-id=\"postcode-input\"]").fill("pl53py")
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== AGE ====================
        page.locator("[data-test-id=\"age-input\"]").click()
        page.locator("[data-test-id=\"age-input\"]").fill(str(age))
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== GENDER ====================
        if gender.lower() == "male":
            page.locator("[data-test-id=\"Male\"]").check()
            page.locator("[data-test-id=\"Male-label\"]").click()
        else:  # Female
            page.locator("[data-test-id=\"Female-label\"]").click()
            page.locator("[data-test-id=\"Female\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== YES QUESTION ====================
        page.get_by_role("radio", name="Yes").check()
        page.locator("[data-test-id=\"answer-0\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== APPROVAL QUESTION ====================
        page.get_by_role("radio", name="It's not been approved yet by").check()
        page.locator("[data-test-id=\"answer-0\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== TIMING QUESTION ====================
        page.get_by_role("radio", name="In less than 6 hours").check()
        page.locator("[data-test-id=\"answer-0\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== SERVICE SELECTION ====================
        page.get_by_text("This service needs more").click()
        page.locator("[data-test-id=\"EP-refer-link\"]").click()
        page.locator("[data-test-id=\"available-service-text\"]").click()
        page.locator("[data-test-id=\"service-details-2000108964\"] [data-test-id=\"start-referral\"]").click()
        
        # ==================== PATIENT NAME ====================
        page.locator("[data-test-id=\"patient-forename-input\"]").click()
        page.locator("[data-test-id=\"patient-forename-input\"]").fill(forename)
        page.locator("[data-test-id=\"patient-forename-input\"]").press("Tab")
        page.locator("[data-test-id=\"patient-surname-input\"]").fill(surname)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== DATE OF BIRTH ====================
        page.get_by_text("For example, 15 3").click()
        page.locator("[data-test-id=\"dob-day-input\"]").click()
        page.locator("[data-test-id=\"dob-day-input\"]").fill(dob_day)
        page.locator("[data-test-id=\"dob-month-input\"]").click()
        page.locator("[data-test-id=\"dob-month-input\"]").fill(dob_month)
        page.locator("[data-test-id=\"dob-year-input\"]").click()
        page.locator("[data-test-id=\"dob-year-input\"]").fill(dob_year)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== TELEPHONE NUMBER ====================
        page.locator("[data-test-id=\"telephonenumber-label\"]").click()
        page.locator("[data-test-id=\"telephonenumber-input\"]").click()
        page.locator("[data-test-id=\"telephonenumber-input\"]").fill("01752773335")
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PHARMACY SELECTION ====================
        page.locator("[data-test-id=\"heading-text\"]").click()
        page.get_by_role("button", name="Honicknowle Pharmacy, 8").click()
        
        # ==================== HOME ADDRESS ====================
        page.locator("[data-test-id=\"home-address-no-input\"]").check()
        page.locator("[data-test-id=\"home-address-no-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== HOME POSTCODE ====================
        page.locator("[data-test-id=\"home-postcode-input\"]").click()
        page.locator("[data-test-id=\"home-postcode-input\"]").fill(home_postcode)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== COMMUNICATION PREFERENCE ====================
        page.locator("[data-test-id=\"none-label\"]").click()
        page.get_by_role("heading", name="How should we send your").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        print("\n✅ Form completed successfully!")
        print("\n📋 Browser window remains open for review purposes.")
        print("Close the browser window manually when done.")
    
    except Exception as e:
        print(f"\n❌ Error during automation: {str(e)}")
        context.close()
        browser.close()
        raise


if __name__ == "__main__":
    # Example usage
    run_with_params(
        forename="isaac",
        surname="newton",
        gender="Male",
        dob_day="10",
        dob_month="5",
        dob_year="1981",
        age=44,
        home_postcode="po123ru"
    )
    
    # Keep the script running so browser stays open
    input("\n⏸️  Press ENTER to close the browser and exit...")
    print("Closing browser...")
