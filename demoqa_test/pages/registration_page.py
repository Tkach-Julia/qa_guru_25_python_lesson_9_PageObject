from pathlib import Path

from selene import browser, have, be, by
from selenium.webdriver.support.select import Select


class RegistrationPage:
    def __init__(self):
        self.first_name = browser.element("#firstName")
        self.last_name = browser.element("#lastName")
        self.email = browser.element("#userEmail")
        self.gender_female = browser.element('#gender-radio-2')
        self.mobile = browser.element("#userNumber")
        self.date_of_birth = browser.element("#dateOfBirthInput")
        self.subjects = browser.element('#subjectsInput')
        self.hobby_reading = browser.element('#hobbies-checkbox-2')
        self.picture = browser.element("#uploadPicture")
        self.current_address = browser.element('#currentAddress')
        self.state = browser.element("#state")
        self.city = browser.element("#city")
        self.submit_button = browser.element("#submit")
        self.modal_table = browser.element('.table')
        self.registered_user_data = browser.element('.table').all('td').even

    def open(self):
        browser.open("https://demoqa.com/automation-practice-form")
        return self

    def fill_first_name(self, value: str):
        self.first_name.type(value)
        return self

    def fill_last_name(self, value: str):
        self.last_name.type(value)
        return self

    def fill_email(self, value: str):
        self.email.type(value)
        return self

    def select_female_gender(self):
        self.gender_female.click()
        return self

    def fill_mobile(self, value: str):
        self.mobile.type(value)
        return self

    def fill_date_of_birth(self, date_string: str):
        self.date_of_birth.click()

        day, month_abbr, year = date_string.split()

        year_dropdown = browser.element('.react-datepicker__year-select')()
        Select(year_dropdown).select_by_visible_text(year)

        months_full = {
            'Jan': 'January', 'Feb': 'February', 'Mar': 'March',
            'Apr': 'April', 'May': 'May', 'Jun': 'June',
            'Jul': 'July', 'Aug': 'August', 'Sep': 'September',
            'Oct': 'October', 'Nov': 'November', 'Dec': 'December'
        }
        full_month_name = months_full[month_abbr]
        month_dropdown = browser.element('.react-datepicker__month-select')()
        Select(month_dropdown).select_by_visible_text(full_month_name)

        day_locator = (f"//div[contains(@class, 'react-datepicker__day')][not("
                       f"contains(@class, 'outside-month'))][text()='{day}']")
        browser.element(day_locator).click()

        return self

    def select_subjects(self, value: str):
        self.subjects.type(value).press_enter()
        return self

    def select_hobby_reading(self):
        self.hobby_reading.click()
        return self

    def upload_picture(self):
        file_path = (Path(__file__).parent.parent / 'demoqa_test/resources/artGalery.png')
        self.picture.send_keys(str(file_path.resolve()))
        return self

    def fill_address(self, value: str):
        self.current_address.type(value).press_enter()
        return self

    def select_state(self, value: str):
        self.state.with_(timeout=browser.config.timeout * 2).click()
        self.state.element(by.text(value)).click()
        return self

    def select_city(self, value: str):
        self.city.click()
        self.city.element(by.text(value)).click()
        return self

    def submit(self):
        self.submit_button.click()
        return self

    def verify_modal_table(self):
        self.modal_table.should(be.visible)
        return self

    def verify_registered_user_data(
            self,
            full_name: str,
            email: str,
            gender: str,
            mobile: str,
            date_of_birth: str,
            subjects: str,
            hobbies_reading: str,
            current_address: str,
            state_city: str,
            picture="artGalery.png",
    ):
        expected_data = [
            full_name,
            email,
            gender,
            mobile,
            date_of_birth,
            subjects,
            hobbies_reading,
            picture,
            current_address,
            state_city
        ]
        for i, element in enumerate(self.registered_user_data):
            element.should(have.text(expected_data[i]))

        return self
