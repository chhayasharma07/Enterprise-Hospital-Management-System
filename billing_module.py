import logging
import validation_module
import appointment_module
import doctor_module

bills=[]

def generate_bill():

    try:

        bill_id=input("Enter Bill ID : ")

        if validation_module.validate_bill_id(bill_id,bills)==False:
            print("Invalid or Duplicate Bill ID.")
            return

        appointment_id=input("Enter Appointment ID : ")

        appointment_found=False
        patient_id=""
        doctor_id=""

        for appointment in appointment_module.appointments:

            if appointment["appointment_id"]==appointment_id:

                if appointment["status"]!="Completed":
                    print("Bill Can Be Generated Only For Completed Appointment.")
                    return

                appointment_found=True
                patient_id=appointment["patient_id"]
                doctor_id=appointment["doctor_id"]
                break

        if appointment_found==False:
            print("Appointment Not Found.")
            return

        for bill in bills:
            if bill["appointment_id"]==appointment_id:
                print("Bill Already Generated.")
                return

        consultation_fee=0

        for doctor in doctor_module.doctors:
            if doctor["doctor_id"]==doctor_id:
                consultation_fee=doctor["consultation_fee"]
                break

        medicine_charge=float(input("Enter Medicine Charge : "))

        if validation_module.validate_amount(medicine_charge)==False:
            print("Invalid Amount.")
            return

        test_charge=float(input("Enter Test Charge : "))

        if validation_module.validate_amount(test_charge)==False:
            print("Invalid Amount.")
            return

        other_charge=float(input("Enter Other Charge : "))

        if validation_module.validate_amount(other_charge)==False:
            print("Invalid Amount.")
            return

        total_amount=consultation_fee+medicine_charge+test_charge+other_charge

        bill={
        "bill_id":bill_id,
        "appointment_id":appointment_id,
        "patient_id":patient_id,
        "doctor_id":doctor_id,
        "consultation_fee":consultation_fee,
        "medicine_charge":medicine_charge,
        "test_charge":test_charge,
        "other_charge":other_charge,
        "total_amount":total_amount,
        "payment_status":"Pending"
        }

        bills.append(bill)

        print("Bill Generated Successfully.")
        print("Total Amount :",total_amount)

        logging.info(f"Bill {bill_id} Generated.")

    except ValueError:
        print("Please Enter Valid Input.")

    except Exception as e:
        print(e)
        logging.error(str(e))

    finally:
        print("Generate Bill Operation Completed.")


def view_all_bills():

    try:

        if len(bills)==0:
            print("No Bills Found.")
            return

        for bill in bills:

            print("--------------------------------------")
            print("Bill ID :",bill["bill_id"])
            print("Appointment ID :",bill["appointment_id"])
            print("Patient ID :",bill["patient_id"])
            print("Doctor ID :",bill["doctor_id"])
            print("Consultation Fee :",bill["consultation_fee"])
            print("Medicine Charge :",bill["medicine_charge"])
            print("Test Charge :",bill["test_charge"])
            print("Other Charge :",bill["other_charge"])
            print("Total Amount :",bill["total_amount"])
            print("Payment Status :",bill["payment_status"])

    except Exception as e:
        print(e)

    finally:
        print("View Bills Operation Completed.")


def search_patient_bills():

    try:

        patient_id=input("Enter Patient ID : ")

        found=False

        for bill in bills:

            if bill["patient_id"]==patient_id:

                found=True

                print("--------------------------------------")
                print("Bill ID :",bill["bill_id"])
                print("Appointment ID :",bill["appointment_id"])
                print("Doctor ID :",bill["doctor_id"])
                print("Consultation Fee :",bill["consultation_fee"])
                print("Medicine Charge :",bill["medicine_charge"])
                print("Test Charge :",bill["test_charge"])
                print("Other Charge :",bill["other_charge"])
                print("Total Amount :",bill["total_amount"])
                print("Payment Status :",bill["payment_status"])

        if found==False:
            print("No Bills Found.")

    except Exception as e:
        print(e)

    finally:
        print("Search Bill Operation Completed.")


def update_payment_status():

    try:

        bill_id=input("Enter Bill ID : ")

        for bill in bills:

            if bill["bill_id"]==bill_id:

                print("1.Paid")
                print("2.Pending")

                choice=int(input("Enter Choice : "))

                if choice==1:
                    bill["payment_status"]="Paid"

                elif choice==2:
                    bill["payment_status"]="Pending"

                else:
                    print("Invalid Choice.")
                    return

                print("Payment Status Updated Successfully.")
                logging.info(f"Bill {bill_id} Payment Updated.")
                return

        print("Bill Not Found.")

    except ValueError:
        print("Please Enter Valid Choice.")

    except Exception as e:
        print(e)

    finally:
        print("Update Payment Status Operation Completed.")