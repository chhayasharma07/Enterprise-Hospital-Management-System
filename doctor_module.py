import logging
import validation_module

doctors=[]

def add_doctor():

    try:

        doctor_id=input("Enter Doctor ID : ")

        if validation_module.validate_doctor_id(doctor_id,doctors)==False:
            print("Invalid or Duplicate Doctor ID.")
            logging.warning("Duplicate Doctor ID.")
            return

        doctor_name=input("Enter Doctor Name : ")

        if validation_module.validate_name(doctor_name)==False:
            print("Invalid Doctor Name.")
            return

        department=input("Enter Department : ")

        if department.strip()=="":
            print("Department Cannot Be Empty.")
            return

        consultation_fee=float(input("Enter Consultation Fee : "))

        if validation_module.validate_amount(consultation_fee)==False:
            print("Invalid Consultation Fee.")
            return

        availability_status=input("Enter Availability Status : ")

        if availability_status.lower()!="available" and availability_status.lower()!="unavailable" and availability_status.lower()!="on leave":
            print("Invalid Availability Status.")
            return

        doctor={
        "doctor_id":doctor_id,
        "doctor_name":doctor_name,
        "department":department,
        "consultation_fee":consultation_fee,
        "availability_status":availability_status
        }

        doctors.append(doctor)

        print("Doctor Added Successfully.")
        logging.info(f"Doctor {doctor_id} Added Successfully.")

    except ValueError:
        print("Please Enter Valid Input.")
        logging.error("ValueError")

    except Exception as e:
        print(e)
        logging.error(str(e))

    finally:
        print("Add Doctor Operation Completed.")


def view_all_doctors():

    try:

        if len(doctors)==0:
            print("No Doctors Found.")
            return

        for doctor in doctors:

            print("--------------------------------")
            print("Doctor ID :",doctor["doctor_id"])
            print("Doctor Name :",doctor["doctor_name"])
            print("Department :",doctor["department"])
            print("Consultation Fee :",doctor["consultation_fee"])
            print("Availability :",doctor["availability_status"])

    except Exception as e:
        print(e)

    finally:
        print("View Doctor Operation Completed.")


def search_doctor():

    try:

        if len(doctors)==0:
            print("No Doctors Found.")
            return

        print("1.Doctor ID")
        print("2.Doctor Name")
        print("3.Department")
        print("4.Availability Status")

        choice=int(input("Enter Choice : "))

        value=input("Enter Search Value : ").lower()

        found=False

        for doctor in doctors:

            if choice==1 and doctor["doctor_id"].lower()==value:
                found=True

            elif choice==2 and doctor["doctor_name"].lower()==value:
                found=True

            elif choice==3 and doctor["department"].lower()==value:
                found=True

            elif choice==4 and doctor["availability_status"].lower()==value:
                found=True

            else:
                continue

            print("--------------------------------")
            print("Doctor ID :",doctor["doctor_id"])
            print("Doctor Name :",doctor["doctor_name"])
            print("Department :",doctor["department"])
            print("Consultation Fee :",doctor["consultation_fee"])
            print("Availability :",doctor["availability_status"])

        if found==False:
            print("Doctor Not Found.")

    except ValueError:
        print("Please Enter Valid Choice.")

    except Exception as e:
        print(e)

    finally:
        print("Search Doctor Operation Completed.")