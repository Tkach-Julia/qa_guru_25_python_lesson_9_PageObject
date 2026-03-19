from demoqa_test.pages.registration_page import RegistrationPage


registration_page = RegistrationPage()


def test_fill_form():
    (
        registration_page
        .open()
        .fill_first_name("Julia")
        .fill_last_name("Tkach")
        .fill_email("test.email@gmail.com")
        .select_female_gender()
        .fill_mobile("1234567890")
        .fill_date_of_birth("10 Mar 1990")
        .select_subjects("Arts")
        .select_hobby_reading()
        .upload_picture()
        .fill_address("город Москва, ул Проспект Мира, 97")
        .select_state("NCR")
        .select_city("Delhi")
        .submit()
        .verify_modal_table()
        .verify_registered_user_data(
            full_name="Julia Tkach",
            email="test.email@gmail.com",
            gender="Female",
            mobile="1234567890",
            date_of_birth="10 March,1990",
            subjects="Arts",
            hobbies_reading="Reading",
            picture="artGalery.png",
            current_address="город Москва, ул Проспект Мира, 97",
            state_city="NCR Delhi"
        )
    )