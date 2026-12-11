import uuid
import logging

logger = logging.getLogger(__name__)

def build_user(**overrides) -> dict:
    user = {
        "name": "Test User",
        "email": f"qa_{uuid.uuid4().hex[:8]}@example.com",
        "password": "Test12345!",
        "title": "Mrs",
        "birth_date": "10",
        "birth_month": "5",
        "birth_year": "1990",
        "firstname": "Test",
        "lastname": "User",
        "company": "QA",
        "address1": "Main St 1",
        "address2": "",
        "country": "Canada",
        "zipcode": "00001",
        "state": "Ontario",
        "city": "Toronto",
        "mobile_number": "500600700",
    }
    user.update(overrides)
    logger.info("Test user data: email=%s password=%s", user["email"], user["password"])
    return user