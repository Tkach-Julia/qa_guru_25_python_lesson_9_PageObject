from dataclasses import dataclass
from pathlib import Path


@dataclass
class UserData:
    first_name: str
    last_name: str
    email: str
    gender: str
    phone: str
    date_of_birth: str
    subjects: str
    hobby: str
    picture: Path
    address: str
    state: str
    city: str


female_user = UserData(
    first_name='Julia',
    last_name='Tkach',
    email='test.email@gmail.com',
    gender='Female',
    phone='1234567890',
    date_of_birth='10 Mar,1990',
    subjects='Arts',
    hobby='Reading',
    picture=Path(__file__).parent.parent / 'resources/artGalery.png',
    address='город Москва, ул Проспект Мира, 97',
    state='NCR',
    city='Delhi',
)
