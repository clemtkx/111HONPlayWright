import re
import subprocess
from playwright.sync_api import Playwright, sync_playwright, expect


def run_with_params(forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS 111 Constipation triage automation with provided parameters.
    """
    # Keep browser open for review - don't use 'with' statement
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False, args=["--start-minimized"])
    context = browser.new_context()
    page = context.new_page()
    
    # Minimize the browser window using Windows command
    import time
    time.sleep(1)  # Give browser time to start
    subprocess.run(["powershell", "-Command", "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('%+{TAB}'); [System.Windows.Forms.Application]::DoEvents()"])
    
    try:
        # ==================== INITIAL NAVIGATION ====================
        page.goto("https://111.nhs.uk/Location/TriageStart")
        
        # ==================== POSTCODE ====================
        page.locator("[data-test-id=\"postcode-input\"]").click()
        page.locator("[data-test-id=\"postcode-input\"]").fill("PL53PY") # Honicknowle Postcode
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
            page.locator("[data-test-id=\"Female\"]").check()
            page.locator("[data-test-id=\"Female-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== SEARCH FOR CONSTIPATION ====================
        page.locator("[data-test-id=\"top-search-link\"]").click()
        page.locator("[data-test-id=\"search-box\"]").click()
        page.locator("[data-test-id=\"search-box\"]").fill("constipation")
        page.locator("[data-test-id=\"search-button\"]").click()
        page.get_by_role("link", name="Constipation").click()
        
        # ==================== CONSENT ====================
        page.get_by_role("button", name="I understand").click()
        
        # ==================== TRIAGE QUESTIONS ====================
        # Question 1: Chest skin - I cannot check
        page.get_by_role("heading", name="Does the skin on your chest,").click()
        page.get_by_role("radio", name="I cannot check").check()
        if gender.lower() == "male":
            page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 2: Skin pale/grey - No
        page.get_by_role("heading", name="Is your skin very pale, grey").click()
        page.get_by_role("radio", name="No").check()
        if gender.lower() == "male":
            page.locator("[data-test-id=\"answer-1\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 3: Lips/tongue blue - No
        page.get_by_role("heading", name="Do your lips, tongue or gums").click()
        page.get_by_role("radio", name="No").check()
        if gender.lower() == "male":
            page.locator("[data-test-id=\"answer-1\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 4: Been sick - No
        page.get_by_role("heading", name="Have you been sick (vomited)?").click()
        page.get_by_role("radio", name="No", exact=True).check()
        if gender.lower() == "male":
            page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Question 5: Bleeding - No
        page.get_by_role("heading", name="Have you had any bleeding").click()
        page.get_by_role("radio", name="No", exact=True).check()
        if gender.lower() == "male":
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"answer-2\"]").click() # Double click in original male script
        page.locator("[data-test-id=\"next-button\"]").click()

        # ⚠️ CRITICAL: GENDER-SPECIFIC BRANCHING
        if gender.lower() == "female":
            # Question 6 (Female ONLY): "Is there a chance you're [pregnant]"
            page.get_by_role("heading", name="Is there a chance you're").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 7 (Female): Pain in tummy - No
            page.get_by_role("heading", name="Have you got any pain in your").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 8 (Female): Lump like red grape - No
            page.get_by_role("heading", name="Is there a lump like a red").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 9 (Female): Suddenly confused - No
            page.get_by_role("heading", name="Have you suddenly become").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 10 (Female): Either of following - No
            page.get_by_role("heading", name="Have you got either of the").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 11 (Female): Pain around back passage - No
            page.get_by_role("heading", name="Is there any pain inside or").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 12 (Female): New lump - No (Different from Male)
            page.get_by_role("heading", name="Have you got a new lump, sore").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 13 (Female): High temperature - No
            page.get_by_role("heading", name="Have you had a high").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 14 (Female): Either of these - No
            page.get_by_role("heading", name="Do you have either of these?").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 15 (Female): Drinking much less - No
            page.get_by_role("heading", name="Have you been drinking much").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 16 (Female): "I feel there's a lump coming out of my bottom"
            page.get_by_role("radio", name="I feel there's a lump coming out of my bottom").check()
            page.locator("[data-test-id=\"next-button\"]").click()

        else: # Male
            # Question 6 (Male): Pain in tummy - No
            page.get_by_role("heading", name="Have you got any pain in your").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 7 (Male): Lump like red grape - No
            page.get_by_role("heading", name="Is there a lump like a red").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 8 (Male): Suddenly confused - No
            page.get_by_role("heading", name="Have you suddenly become").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 9 (Male): Either of following - No
            page.get_by_role("heading", name="Have you got either of the").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-3\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 10 (Male): Pain around back passage - No
            page.get_by_role("heading", name="Is there any pain inside or").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 11 (Male): New lump - YES (Different from Female)
            page.get_by_role("heading", name="Have you got a new lump, sore").click()
            page.get_by_role("radio", name="Yes").check()
            page.locator("[data-test-id=\"answer-0\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 12 (Male): High temperature - No
            page.get_by_role("heading", name="Have you had a high").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-3\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 13 (Male): Either of these - No
            page.get_by_role("heading", name="Do you have either of these?").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-3\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()
            
            # Question 14 (Male): Drinking much less - No
            page.get_by_role("heading", name="Have you been drinking much").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"answer-2\"]").click()
            page.locator("[data-test-id=\"next-button\"]").click()

        # ==================== PHARMACY REFERRAL ====================
        if gender.lower() == "female":
             page.locator("[data-test-id=\"recommended-or-other-services-header\"]").click()

        page.locator("[data-test-id=\"CPCS-refer-link\"]").click()
        page.locator("[data-test-id=\"service-details-2000108961\"] [data-test-id=\"start-referral\"]").click() # Honicknowle ID
        
        # ==================== INFORMANT TYPE ====================
        page.locator("[data-test-id=\"Informant_Self\"]").check()
        page.locator("[data-test-id=\"informant-type-self-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PATIENT NAME ====================
        page.locator("[data-test-id=\"patient-forename-input\"]").click()
        page.locator("[data-test-id=\"patient-forename-input\"]").fill(forename)
        page.locator("[data-test-id=\"patient-surname-input\"]").fill(surname)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== DATE OF BIRTH ====================
        page.locator("[data-test-id=\"dob-day-input\"]").click()
        page.locator("[data-test-id=\"dob-day-input\"]").fill(dob_day)
        page.locator("[data-test-id=\"dob-month-input\"]").click()
        page.locator("[data-test-id=\"dob-month-input\"]").fill(dob_month)
        page.locator("[data-test-id=\"dob-year-input\"]").click()
        page.locator("[data-test-id=\"dob-year-input\"]").fill(dob_year)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== TELEPHONE NUMBER ====================
        page.locator("[data-test-id=\"telephonenumber-input\"]").click()
        page.locator("[data-test-id=\"telephonenumber-input\"]").fill("01752773335") # Honicknowle Phone
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== PHARMACY SELECTION ====================
        page.get_by_role("button", name="Honicknowle Pharmacy, 8").click() # Honicknowle Button
        
        # ==================== HOME ADDRESS ====================
        page.locator("[data-test-id=\"home-address-no-input\"]").check()
        page.locator("[data-test-id=\"home-address-no-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== HOME POSTCODE ====================
        page.locator("[data-test-id=\"home-postcode-input\"]").click()
        page.locator("[data-test-id=\"home-postcode-input\"]").fill(home_postcode)
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # ==================== COMMUNICATION PREFERENCE ====================
        page.locator("[data-test-id=\"communicationTypeNone\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        
        print("\n✅ Constipation referral completed successfully!")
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
        home_postcode="pl52sr"
    )
    
    # Keep the script running so browser stays open
    input("\n⏸️  Press ENTER to close the browser and exit...")
    print("Closing browser...")
