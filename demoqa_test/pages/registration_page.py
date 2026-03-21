from pathlib import Path

from selene import browser, have, be, by
from selenium.webdriver.support.select import Select

from demoqa_test.models.user_data import UserData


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
        self.modal_table = browser.element('#example-modal-sizes-title-lg')
        self.registered_user_data = browser.element('.table').all('td').even

    def open(self):
        browser.open("https://demoqa.com/automation-practice-form")
        return self

    def fill_date_of_birth(self, date_string: str):
        self.date_of_birth.click()

        day, rest = date_string.split()
        month_abbr, year = rest.split(',')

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

    def fill(self, user: UserData):
        self.first_name.type(user.first_name)
        self.last_name.type(user.last_name)
        self.email.type(user.email)
        self.gender_female.click()
        self.mobile.type(user.phone)
        self.fill_date_of_birth(user.date_of_birth)
        self.subjects.type(user.subjects).press_enter()
        self.hobby_reading.click()
        self.picture.send_keys(str(user.picture.resolve()))
        self.current_address.type(user.address).press_enter()
        self.state.with_(timeout=browser.config.timeout * 2).click()
        self.state.element(by.text(user.state)).click()
        self.city.click()
        self.city.element(by.text(user.city)).click()
        return self

    def register(self, user: UserData):
        self.fill(user)
        self.submit_button.click()
        return self

    def should_have_registered(self, user: UserData):
        self.modal_table.should(
            have.exact_text('Thanks for submitting the form')
        )
        self.registered_user_data.should(
            have.exact_texts(
                f'{user.first_name} {user.last_name}',
                f'{user.email}',
                f'{user.gender}',
                f'{user.phone}',
                f'10 March,1990',
                f'{user.subjects}',
                f'{user.hobby}',
                f'artGalery.png',
                f'{user.address}',
                f'{user.state} {user.city}',
            )
        )