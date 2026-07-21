import patient_module
import doctor_module
import appointment_module
import billing_module

def total_patients():

    print("Total Patients :",len(patient_module.patients))


def total_doctors():

    print("Total Doctors :",len(doctor_module.doctors))


def total_appointments():

    print("Total Appointments :",len(appointment_module.appointments))


def completed_appointments():

    count=0

    for appointment in appointment_module.appointments:

        if appointment["status"]=="Completed":
            count=count+1

    print("Completed Appointments :",count)


def cancelled_appointments():

    count=0

    for appointment in appointment_module.appointments:

        if appointment["status"]=="Cancelled":
            count=count+1

    print("Cancelled Appointments :",count)


def pending_payments():

    count=0

    amount=0

    for bill in billing_module.bills:

        if bill["payment_status"]=="Pending":

            count=count+1
            amount=amount+bill["total_amount"]

    print("Pending Bills :",count)
    print("Pending Amount :",amount)


def paid_payments():

    count=0

    amount=0

    for bill in billing_module.bills:

        if bill["payment_status"]=="Paid":

            count=count+1
            amount=amount+bill["total_amount"]

    print("Paid Bills :",count)
    print("Collected Amount :",amount)


def doctor_wise_appointments():

    if len(doctor_module.doctors)==0:
        print("No Doctors Found.")
        return

    for doctor in doctor_module.doctors:

        count=0

        for appointment in appointment_module.appointments:

            if appointment["doctor_id"]==doctor["doctor_id"]:
                count=count+1

        print(doctor["doctor_name"],":",count)


def department_wise_doctors():

    departments=[]

    for doctor in doctor_module.doctors:

        if doctor["department"] not in departments:
            departments.append(doctor["department"])

    for department in departments:

        count=0

        for doctor in doctor_module.doctors:

            if doctor["department"]==department:
                count=count+1

        print(department,":",count)


def hospital_report():

    print("\n==========HOSPITAL REPORT==========")

    total_patients()
    total_doctors()
    total_appointments()
    completed_appointments()
    cancelled_appointments()
    pending_payments()
    paid_payments()

    print("\nDoctor Wise Appointments")
    doctor_wise_appointments()

    print("\nDepartment Wise Doctors")
    department_wise_doctors()