import logging
import validation_module
import patient_module
import doctor_module

appointments=[]

def book_appointment():

    try:

        appointment_id=input("Enter Appointment ID : ")

        if validation_module.validate_appointment_id(appointment_id,appointments)==False:
            print("Invalid or Duplicate Appointment ID.")
            logging.warning("Duplicate Appointment ID.")
            return

        patient_id=input("Enter Patient ID : ")

        patient_found=False

        for patient in patient_module.patients:
            if patient["patient_id"]==patient_id:
                patient_found=True
                break

        if patient_found==False:
            print("Patient Not Found.")
            return

        doctor_id=input("Enter Doctor ID : ")

        doctor_found=False
        department=""
        doctor_name=""

        for doctor in doctor_module.doctors:

            if doctor["doctor_id"]==doctor_id:

                if doctor["availability_status"].lower()!="available":
                    print("Doctor Is Not Available.")
                    return

                doctor_found=True
                doctor_name=doctor["doctor_name"]
                department=doctor["department"]
                break

        if doctor_found==False:
            print("Doctor Not Found.")
            return

        appointment_date=input("Enter Appointment Date : ")

        if validation_module.validate_date(appointment_date)==False:
            print("Invalid Date.")
            return

        appointment_time=input("Enter Appointment Time : ")

        if validation_module.validate_time(appointment_time)==False:
            print("Invalid Time.")
            return

        for appointment in appointments:

            if appointment["doctor_id"]==doctor_id and appointment["appointment_date"]==appointment_date and appointment["appointment_time"]==appointment_time:

                print("Appointment Slot Already Booked.")
                return

        appointment={
        "appointment_id":appointment_id,
        "patient_id":patient_id,
        "doctor_id":doctor_id,
        "doctor_name":doctor_name,
        "department":department,
        "appointment_date":appointment_date,
        "appointment_time":appointment_time,
        "status":"Scheduled"
        }

        appointments.append(appointment)

        print("Appointment Booked Successfully.")
        logging.info(f"Appointment {appointment_id} Booked.")

    except ValueError:
        print("Please Enter Valid Input.")

    except Exception as e:
        print(e)
        logging.error(str(e))

    finally:
        print("Book Appointment Operation Completed.")


def view_all_appointments():

    try:

        if len(appointments)==0:
            print("No Appointments Found.")
            return

        for appointment in appointments:

            print("-------------------------------------")
            print("Appointment ID :",appointment["appointment_id"])
            print("Patient ID :",appointment["patient_id"])
            print("Doctor ID :",appointment["doctor_id"])
            print("Doctor Name :",appointment["doctor_name"])
            print("Department :",appointment["department"])
            print("Date :",appointment["appointment_date"])
            print("Time :",appointment["appointment_time"])
            print("Status :",appointment["status"])

    except Exception as e:
        print(e)

    finally:
        print("View Appointment Operation Completed.")


def cancel_appointment():

    try:

        appointment_id=input("Enter Appointment ID : ")

        for appointment in appointments:

            if appointment["appointment_id"]==appointment_id:

                if appointment["status"]=="Completed":
                    print("Completed Appointment Cannot Be Cancelled.")
                    return

                if appointment["status"]=="Cancelled":
                    print("Appointment Already Cancelled.")
                    return

                appointment["status"]="Cancelled"

                print("Appointment Cancelled Successfully.")
                logging.info(f"Appointment {appointment_id} Cancelled.")
                return

        print("Appointment Not Found.")

    except Exception as e:
        print(e)

    finally:
        print("Cancel Appointment Operation Completed.")


def complete_appointment():

    try:

        appointment_id=input("Enter Appointment ID : ")

        for appointment in appointments:

            if appointment["appointment_id"]==appointment_id:

                if appointment["status"]=="Cancelled":
                    print("Cancelled Appointment Cannot Be Completed.")
                    return

                if appointment["status"]=="Completed":
                    print("Appointment Already Completed.")
                    return

                appointment["status"]="Completed"

                print("Appointment Completed Successfully.")
                logging.info(f"Appointment {appointment_id} Completed.")
                return

        print("Appointment Not Found.")

    except Exception as e:
        print(e)

    finally:
        print("Complete Appointment Operation Completed.")