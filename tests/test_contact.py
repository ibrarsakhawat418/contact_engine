from app.contact import Contact


def test_contact_stores_details():
    contact = Contact(1, " Ali ", "+923001234567", " ali@gmail.com ")
    assert contact.contact_id == 1
    assert contact.name == "Ali"
    assert contact.phone == "+923001234567"
    assert contact.email == "ali@gmail.com"
