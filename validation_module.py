def validate_patient_id(patient_id,patients):
    if patient_id.strip()=="":
        return False

    for patient in patients:
        if patient["patient_id"]==patient_id:
            return False

    return True


def validate_doctor_id(doctor_id,doctors):
    if doctor_id.strip()=="":
        return False

    for doctor in doctors:
        if doctor["doctor_id"]==doctor_id:
            return False

    return True


def validate_appointment_id(appointment_id,appointments):
    if appointment_id.strip()=="":
        return False

    for appointment in appointments:
        if appointment["appointment_id"]==appointment_id:
            return False

    return True


def validate_bill_id(bill_id,bills):
    if bill_id.strip()=="":
        return False

    for bill in bills:
        if bill["bill_id"]==bill_id:
            return False

    return True


def validate_name(name):
    if name.replace(" ","").isalpha():
        return True

    return False


def validate_age(age):
    if age>=1 and age<=120:
        return True

    return False


def validate_gender(gender):
    gender=gender.lower()

    if gender=="male" or gender=="female" or gender=="other":
        return True

    return False


def validate_contact(contact):
    if len(contact)==10 and contact.isdigit():
        return True

    return False


def validate_city(city):
    if city.strip()=="":
        return False

    return True


def validate_blood_group(bg):
    bg=bg.upper()

    blood_groups=[
    "A+","A-",
    "B+","B-",
    "AB+","AB-",
    "O+","O-"
    ]

    if bg in blood_groups:
        return True

    return False


def validate_amount(amount):
    if amount>=0:
        return True

    return False


def validate_status(status):
    status=status.lower()

    if status=="available" or status=="unavailable" or status=="on leave":
        return True

    if status=="paid" or status=="pending":
        return True

    if status=="scheduled" or status=="completed" or status=="cancelled":
        return True

    return False


def validate_date(date):
    if date.strip()=="":
        return False

    return True


def validate_time(time):
    if time.strip()=="":
        return False

    return True