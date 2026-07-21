import logging
import validation_module

patients=[]

def register_patient():
    try:

        patient_id=input("Enter Patient ID : ")

        if validation_module.validate_patient_id(patient_id,patients)==False:
            print("Invalid or Duplicate Patient ID.")
            logging.warning("Duplicate Patient ID.")
            return

        name=input("Enter Patient Name : ")

        if validation_module.validate_name(name)==False:
            print("Invalid Name.")
            return

        age=int(input("Enter Age : "))

        if validation_module.validate_age(age)==False:
            print("Invalid Age.")
            return

        gender=input("Enter Gender : ")

        if validation_module.validate_gender(gender)==False:
            print("Invalid Gender.")
            return

        contact=input("Enter Contact Number : ")

        if validation_module.validate_contact(contact)==False:
            print("Invalid Contact Number.")
            return

        city=input("Enter City : ")

        if validation_module.validate_city(city)==False:
            print("Invalid City.")
            return

        blood_group=input("Enter Blood Group : ")

        if validation_module.validate_blood_group(blood_group)==False:
            print("Invalid Blood Group.")
            return

        disease=input("Enter Disease : ")

        patient={
        "patient_id":patient_id,
        "name":name,
        "age":age,
        "gender":gender,
        "contact":contact,
        "city":city,
        "blood_group":blood_group,
        "disease":disease
        }

        patients.append(patient)

        print("Patient Registered Successfully.")
        logging.info(f"Patient {patient_id} Registered.")

    except ValueError:
        print("Please Enter Valid Input.")
        logging.error("ValueError")

    except Exception as e:
        print(e)
        logging.error(str(e))

    finally:
        print("Register Patient Operation Completed.")


def view_all_patients():

    try:

        if len(patients)==0:
            print("No Patients Found.")
            return

        for patient in patients:

            print("---------------------------------")
            print("Patient ID :",patient["patient_id"])
            print("Name :",patient["name"])
            print("Age :",patient["age"])
            print("Gender :",patient["gender"])
            print("Contact :",patient["contact"])
            print("City :",patient["city"])
            print("Blood Group :",patient["blood_group"])
            print("Disease :",patient["disease"])

    except Exception as e:
        print(e)

    finally:
        print("View Patient Operation Completed.")


def search_patient():

    try:

        if len(patients)==0:
            print("No Patients Found.")
            return

        print("1.Patient ID")
        print("2.Name")
        print("3.Contact Number")
        print("4.City")
        print("5.Disease")
        print("6.Blood Group")

        choice=int(input("Enter Choice : "))

        value=input("Enter Search Value : ").lower()

        found=False

        for patient in patients:

            if choice==1 and patient["patient_id"].lower()==value:
                found=True

            elif choice==2 and patient["name"].lower()==value:
                found=True

            elif choice==3 and patient["contact"]==value:
                found=True

            elif choice==4 and patient["city"].lower()==value:
                found=True

            elif choice==5 and patient["disease"].lower()==value:
                found=True

            elif choice==6 and patient["blood_group"].lower()==value:
                found=True

            else:
                continue

            print("---------------------------------")
            print("Patient ID :",patient["patient_id"])
            print("Name :",patient["name"])
            print("Age :",patient["age"])
            print("Gender :",patient["gender"])
            print("Contact :",patient["contact"])
            print("City :",patient["city"])
            print("Blood Group :",patient["blood_group"])
            print("Disease :",patient["disease"])

        if found==False:
            print("Patient Not Found.")

    except Exception as e:
        print(e)

    finally:
        print("Search Operation Completed.")


def update_patient():

    try:

        patient_id=input("Enter Patient ID : ")

        for patient in patients:

            if patient["patient_id"]==patient_id:

                patient["name"]=input("Enter New Name : ")
                patient["age"]=int(input("Enter New Age : "))
                patient["contact"]=input("Enter New Contact : ")
                patient["city"]=input("Enter New City : ")
                patient["blood_group"]=input("Enter New Blood Group : ")
                patient["disease"]=input("Enter New Disease : ")

                print("Patient Updated Successfully.")
                logging.info(f"{patient_id} Updated.")
                return

        print("Patient Not Found.")

    except Exception as e:
        print(e)

    finally:
        print("Update Operation Completed.")


def delete_patient(appointments):

    try:

        patient_id=input("Enter Patient ID : ")

        for appointment in appointments:

            if appointment["patient_id"]==patient_id and appointment["status"]=="Scheduled":
                print("Cannot Delete Patient.")
                print("Scheduled Appointment Exists.")
                return

        for patient in patients:

            if patient["patient_id"]==patient_id:

                choice=input("Are You Sure(Y/N):")

                if choice.lower()=="y":
                    patients.remove(patient)
                    print("Patient Deleted Successfully.")
                    logging.info(f"{patient_id} Deleted.")

                return

        print("Patient Not Found.")

    except Exception as e:
        print(e)

    finally:
        print("Delete Operation Completed.")
        