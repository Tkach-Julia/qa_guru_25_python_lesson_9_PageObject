from demoqa_test.models import user_data
from demoqa_test.pages.registration_page import RegistrationPage



def test_fill_form():
    female_user = user_data.female_user
    registration_page = RegistrationPage()

    registration_page.open()
    registration_page.register(female_user)
    registration_page.should_have_registered(female_user)