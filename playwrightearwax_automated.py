import re
import subprocess
from playwright.sync_api import Playwright, sync_playwright, expect


def run_with_params(forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS 111 Earwax triage automation with provided parameters.
    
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
        page.goto("https://111.nhs.uk/Location/TriageStart")
        
        # ==================== POSTCODE ====================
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
        else:  # Female
            page.locator("[data-test-id=\"Female\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== CATEGORY SELECTION ====================
        page.get_by_role("link", name="Head, face and neck").click()
        page.get_by_role("link", name="Fluid or wax coming from the").click()
        
        # ==================== CONSENT ====================
        page.get_by_role("button", name="I understand").click()
        
        # ==================== TRIAGE QUESTIONS ====================
        # Question 1: Answer "No" (answer-1)
        page.locator("[data-test-id=\"answer-1\"]").click()
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 2: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 3: Answer "I'm not sure" (answer-1)
        page.locator("[data-test-id=\"answer-1\"]").click()
        page.get_by_role("radio", name="I'm not sure").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 4: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 5: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 6: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 7: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 8: Answer "No" (answer-3)
        page.locator("[data-test-id=\"answer-3\"]").click()
        page.locator("[data-test-id=\"answer-3\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 9: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 10: Answer "No" (answer-2)
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"answer-2\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PHARMACY REFERRAL ====================
        page.locator("[data-test-id=\"CPCS-refer-link\"]").click()
        page.locator("[data-test-id=\"service-details-2000108961\"] [data-test-id=\"start-referral\"]").click()
        
        # ==================== INFORMANT TYPE ====================
        page.locator("[data-test-id=\"informant-type-self-label\"]").click()
        page.locator("[data-test-id=\"Informant_Self\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PATIENT NAME ====================
        page.locator("[data-test-id=\"patient-forename-input\"]").click()
        page.locator("[data-test-id=\"patient-forename-input\"]").fill(forename)
        page.locator("[data-test-id=\"patient-surname-input\"]").fill(surname)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== DATE OF BIRTH ====================
        page.locator("[data-test-id=\"dob-day-input\"]").fill(dob_day)
        page.locator("[data-test-id=\"dob-month-input\"]").fill(dob_month)
        page.locator("[data-test-id=\"dob-year-input\"]").fill(dob_year)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== TELEPHONE NUMBER ====================
        page.locator("[data-test-id=\"telephonenumber-input\"]").fill("01752773335")
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PHARMACY SELECTION ====================
        page.get_by_role("button", name="Honicknowle Pharmacy, 8").click()
        
        # ==================== HOME ADDRESS ====================
        page.locator("[data-test-id=\"home-address-no-label\"]").click()
        page.locator("[data-test-id=\"home-address-no-label\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== HOME POSTCODE ====================
        page.locator("[data-test-id=\"home-postcode-input\"]").click()
        page.locator("[data-test-id=\"home-postcode-input\"]").fill(home_postcode)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== COMMUNICATION PREFERENCE ====================
        page.locator("[data-test-id=\"communicationTypeNone\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        print("\n✅ Earwax referral completed successfully!")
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
