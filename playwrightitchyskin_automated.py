import re
from playwright.sync_api import Playwright, sync_playwright
import subprocess
import sys

def run_with_params(forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Automated itchy skin pathway for NHS 111
    Handles both Male and Female pathways (Female has 1 extra pregnancy question at step 28)
    """
    
    playwright = sync_playwright().start()
    
    try:
        # Launch browser with minimized window
        browser = playwright.chromium.launch(
            headless=False,
            args=['--start-minimized']
        )
        context = browser.new_context()
        page = context.new_page()
        
        # Minimize window using subprocess as backup
        try:
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            subprocess.run([
                'powershell', '-Command',
                '(New-Object -ComObject Shell.Application).MinimizeAll()'
            ], capture_output=True, startupinfo=startupinfo, creationflags=subprocess.CREATE_NO_WINDOW)
        except:
            pass
        
        print("🚀 Starting NHS 111 Itchy Skin pathway automation...")
        print(f"👤 Patient: {forename} {surname}, Gender: {gender}, Age: {age}")
        
        # Step 1: Navigate to NHS 111
        page.goto("https://111.nhs.uk/Location/TriageStart")
        print("✅ Step 1: Navigated to NHS 111")
        
        # Step 2: Enter postcode
        page.locator("[data-test-id=\"postcode-input\"]").click()
        page.locator("[data-test-id=\"postcode-input\"]").fill("pl53py")
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 2: Postcode 'pl53py' entered")
        
        # Step 3: Enter age
        page.locator("[data-test-id=\"age-input\"]").click()
        page.locator("[data-test-id=\"age-input\"]").fill(str(age))
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step 3: Age {age} entered")
        
        # Step 4: Select gender
        if gender.lower() == "male":
            page.locator("[data-test-id=\"Male\"]").check()
            page.locator("[data-test-id=\"Male-label\"]").click()
            print("✅ Step 4: Gender 'Male' selected")
        else:  # Female
            page.locator("[data-test-id=\"Female\"]").check()
            page.locator("[data-test-id=\"Female-label\"]").click()
            print("✅ Step 4: Gender 'Female' selected")
        page.locator("[data-test-id=\"next-button\"]").click()
        
        # Step 5: Select "Skin, hair and nails"
        page.get_by_role("link", name="Skin, hair and nails").click()
        print("✅ Step 5: Category 'Skin, hair and nails' selected")
        
        # Step 6: Select "Any problem affecting the skin"
        page.get_by_role("link", name="Any problem affecting the skin").click()
        print("✅ Step 6: 'Any problem affecting the skin' selected")
        
        # Step 7: Click "I understand"
        page.get_by_role("button", name="I understand").click()
        print("✅ Step 7: Consent given")
        
        # Step 8: Chest skin question - "I cannot check"
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 8: Chest skin - I cannot check")
        
        # Step 9: Pale/grey skin - No
        page.locator("[data-test-id=\"answer-1\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 9: Pale/grey skin - No")
        
        # Step 10: Lips/tongue/gums blue - No
        page.locator("[data-test-id=\"answer-1\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 10: Lips/tongue blue - No")
        
        # Step 11: Main problem - Something else
        page.locator("[data-test-id=\"answer-5\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 11: Main problem - Something else")
        
        # Step 12: Problem one of these - None of these
        page.locator("[data-test-id=\"answer-5\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 12: None of these")
        
        # Step 13: Is it one of the following - Something else
        page.locator("[data-test-id=\"answer-1\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 13: Something else")
        
        # Step 14: Skin blistered - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 14: Skin blistered - No")
        
        # Step 15: Appeared in last 4 weeks - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 15: Appeared recently - No")
        
        # Step 16: Stopping daily activities - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 16: Daily activities - No")
        
        # Step 17: Caused by injury - No
        page.locator("[data-test-id=\"answer-4\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 17: Injury - No")
        
        # Step 18: Looks like blood spots - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 18: Blood spots - No")
        
        # Step 19: Suddenly become confused - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 19: Confused - No")
        
        # Step 20: Breathing harder - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 20: Breathing - No")
        
        # Step 21: Doctor said weakened immune system - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 21: Immune system - No")
        
        # Step 22: More than 3 of symptoms - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 22: Multiple symptoms - No")
        
        # Step 23: Skin peeling off - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 23: Skin peeling - No")
        
        # Step 24: Large area painful - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 24: Large area painful - No")
        
        # Step 25: One area or multiple - Few different areas
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 25: Multiple areas")
        
        # Step 26: High temperature - No
        page.locator("[data-test-id=\"answer-3\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 26: Temperature - No")
        
        # Step 27: Problem began after holiday abroad - No
        page.locator("[data-test-id=\"answer-2\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print("✅ Step 27: Holiday abroad - No")
        
        # ⚠️ CRITICAL: GENDER-SPECIFIC STEP - Only for Female
        if gender.lower() == "female":
            # Step 28 (Female only): Chance you're pregnant - No
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator("[data-test-id=\"next-button\"]").click()
            print("✅ Step 28 (Female only): Pregnancy - No")
        
        # Step 28/29: Contact with chickenpox/shingles - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'29' if gender.lower() == 'female' else '28'}: Chickenpox/shingles contact - No")
        
        # Step 29/30: White of eyes yellow - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'30' if gender.lower() == 'female' else '29'}: Eyes yellow - No")
        
        # Step 30/31: Spots or patches of different colours - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'31' if gender.lower() == 'female' else '30'}: Different colours - No")
        
        # Step 31/32: Contact with measles - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'32' if gender.lower() == 'female' else '31'}: Measles contact - No")
        
        # Step 32/33: Had symptoms in last 2 weeks - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'33' if gender.lower() == 'female' else '32'}: Recent symptoms - No")
        
        # Step 33/34: Doctor told HIV/AIDS - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'34' if gender.lower() == 'female' else '33'}: HIV/AIDS - No")
        
        # Step 34/35: Itching all over - Yes
        page.get_by_role("radio", name="Yes", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'35' if gender.lower() == 'female' else '34'}: Itching all over - Yes")
        
        # Step 35/36: Problem so bad it's unbearable - No
        page.get_by_role("radio", name="No", exact=True).check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'36' if gender.lower() == 'female' else '35'}: Unbearable - No")
        
        # Step 36/37: Refer to pharmacist
        page.locator("[data-test-id=\"CPCS-refer-link\"]").click()
        print(f"✅ Step {'37' if gender.lower() == 'female' else '36'}: Pharmacist referral selected")
        
        # Step 37/38: Select Honicknowle Pharmacy
        try:
            page.locator("[data-test-id=\"service-details-2000108961\"] [data-test-id=\"start-referral\"]").click(timeout=5000)
        except Exception:
            page.locator("button.nhsuk-card__link").filter(
                has_text=re.compile("Honicknowle Pharmacy", re.I)
            ).click(timeout=10000)
        print(f"✅ Step {'38' if gender.lower() == 'female' else '37'}: Honicknowle Pharmacy selected")
        
        # Step 38/39: Who needs help - Me
        page.locator("[data-test-id=\"Informant_Self\"]").check()
        page.locator("[data-test-id=\"informant-type-self-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'39' if gender.lower() == 'female' else '38'}: Informant - Me")
        
        # Step 39/40: Enter name
        page.locator("[data-test-id=\"patient-forename-input\"]").click()
        page.locator("[data-test-id=\"patient-forename-input\"]").fill(forename)
        page.locator("[data-test-id=\"patient-surname-input\"]").click()
        page.locator("[data-test-id=\"patient-surname-input\"]").fill(surname)
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'40' if gender.lower() == 'female' else '39'}: Name entered - {forename} {surname}")
        
        # Step 40/41: Enter DOB
        page.locator("[data-test-id=\"dob-day-input\"]").click()
        page.locator("[data-test-id=\"dob-day-input\"]").fill(str(dob_day))
        page.locator("[data-test-id=\"dob-month-input\"]").click()
        page.locator("[data-test-id=\"dob-month-input\"]").fill(str(dob_month))
        page.locator("[data-test-id=\"dob-year-input\"]").click()
        page.locator("[data-test-id=\"dob-year-input\"]").fill(str(dob_year))
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'41' if gender.lower() == 'female' else '40'}: DOB entered - {dob_day}/{dob_month}/{dob_year}")
        
        # Step 41/42: Enter phone
        page.locator("[data-test-id=\"telephonenumber-input\"]").click()
        page.locator("[data-test-id=\"telephonenumber-input\"]").fill("01752773335")
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'42' if gender.lower() == 'female' else '41'}: Phone number entered")
        
        # Step 42/43: Select address
        page.get_by_role("button", name="Honicknowle Pharmacy, 8").click()
        print(f"✅ Step {'43' if gender.lower() == 'female' else '42'}: Address selected")
        
        # Step 43/44: Home address same - No
        page.locator("[data-test-id=\"home-address-no-input\"]").check()
        page.locator("[data-test-id=\"home-address-no-label\"]").click()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'44' if gender.lower() == 'female' else '43'}: Home address - No")
        
        # Step 44/45: Enter home postcode
        page.locator("[data-test-id=\"home-postcode-input\"]").click()
        page.locator("[data-test-id=\"home-postcode-input\"]").fill(home_postcode)
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'45' if gender.lower() == 'female' else '44'}: Home postcode entered - {home_postcode}")
        
        # Step 45/46: Communication type - None
        page.locator("[data-test-id=\"communicationTypeNone\"]").check()
        page.locator("[data-test-id=\"next-button\"]").click()
        print(f"✅ Step {'46' if gender.lower() == 'female' else '45'}: Communication - None")
        
        print("\n✅ Form completed successfully!")
        print("⏸️  Browser will remain open for review.")
        print("   Close the browser window when done.")
        
        # Maximize browser for final review
        try:
            page.evaluate("window.moveTo(0, 0); window.resizeTo(screen.width, screen.height);")
        except:
            pass
        
        # Keep browser open - only runs if called directly
        if __name__ == "__main__":
            input("\n⏸️  Press ENTER to close the browser and exit...")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        raise


if __name__ == "__main__":
    # Example usage when run directly - test both genders
    print("Testing with Male patient...")
    run_with_params(
        forename="Isaac",
        surname="Newton", 
        gender="Male",
        dob_day="10",
        dob_month="5",
        dob_year="1981",
        age=44,
        home_postcode="pl52sr"
    )
    print("\nTesting with Female patient...")
    run_with_params(
        forename="Jane",
        surname="Doe", 
        gender="Female",
        dob_day="15",
        dob_month="8",
        dob_year="1978",
        age=45,
        home_postcode="pl53py"
    )
