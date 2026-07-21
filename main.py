import logger_module
import patient_module
import doctor_module
import appointment_module
import billing_module
import report_module

while True:

    try:

        print("\n==========ENTERPRISE HEALTHCARE MANAGEMENT SYSTEM==========")

        print("\n1.Patient Management")
        print("2.Doctor Management")
        print("3.Appointment Management")
        print("4.Billing Management")
        print("5.Reports")
        print("6.Exit")

        choice=int(input("Enter Your Choice : "))

        if choice==1:

            while True:

                print("\n-----PATIENT MANAGEMENT-----")
                print("1.Register Patient")
                print("2.View All Patients")
                print("3.Search Patient")
                print("4.Update Patient")
                print("5.Delete Patient")
                print("6.Back")

                patient_choice=int(input("Enter Choice : "))

                if patient_choice==1:
                    patient_module.register_patient()

                elif patient_choice==2:
                    patient_module.view_all_patients()

                elif patient_choice==3:
                    patient_module.search_patient()

                elif patient_choice==4:
                    patient_module.update_patient()

                elif patient_choice==5:
                    patient_module.delete_patient(appointment_module.appointments)

                elif patient_choice==6:
                    break

                else:
                    print("Invalid Choice.")

        elif choice==2:

            while True:

                print("\n-----DOCTOR MANAGEMENT-----")
                print("1.Add Doctor")
                print("2.View All Doctors")
                print("3.Search Doctor")
                print("4.Back")

                doctor_choice=int(input("Enter Choice : "))

                if doctor_choice==1:
                    doctor_module.add_doctor()

                elif doctor_choice==2:
                    doctor_module.view_all_doctors()

                elif doctor_choice==3:
                    doctor_module.search_doctor()

                elif doctor_choice==4:
                    break

                else:
                    print("Invalid Choice.")

        elif choice==3:

            while True:

                print("\n-----APPOINTMENT MANAGEMENT-----")
                print("1.Book Appointment")
                print("2.View All Appointments")
                print("3.Cancel Appointment")
                print("4.Complete Appointment")
                print("5.Back")

                appointment_choice=int(input("Enter Choice : "))

                if appointment_choice==1:
                    appointment_module.book_appointment()

                elif appointment_choice==2:
                    appointment_module.view_all_appointments()

                elif appointment_choice==3:
                    appointment_module.cancel_appointment()

                elif appointment_choice==4:
                    appointment_module.complete_appointment()

                elif appointment_choice==5:
                    break

                else:
                    print("Invalid Choice.")

        elif choice==4:

            while True:

                print("\n-----BILLING MANAGEMENT-----")
                print("1.Generate Bill")
                print("2.View All Bills")
                print("3.Search Patient Bills")
                print("4.Update Payment Status")
                print("5.Back")

                billing_choice=int(input("Enter Choice : "))

                if billing_choice==1:
                    billing_module.generate_bill()

                elif billing_choice==2:
                    billing_module.view_all_bills()

                elif billing_choice==3:
                    billing_module.search_patient_bills()

                elif billing_choice==4:
                    billing_module.update_payment_status()

                elif billing_choice==5:
                    break

                else:
                    print("Invalid Choice.")

        elif choice==5:

            while True:

                print("\n-----REPORTS-----")
                print("1.Total Patients")
                print("2.Total Doctors")
                print("3.Total Appointments")
                print("4.Completed Appointments")
                print("5.Cancelled Appointments")
                print("6.Pending Payments")
                print("7.Paid Payments")
                print("8.Doctor Wise Appointments")
                print("9.Department Wise Doctors")
                print("10.Complete Hospital Report")
                print("11.Back")

                report_choice=int(input("Enter Choice : "))

                if report_choice==1:
                    report_module.total_patients()

                elif report_choice==2:
                    report_module.total_doctors()

                elif report_choice==3:
                    report_module.total_appointments()

                elif report_choice==4:
                    report_module.completed_appointments()

                elif report_choice==5:
                    report_module.cancelled_appointments()

                elif report_choice==6:
                    report_module.pending_payments()

                elif report_choice==7:
                    report_module.paid_payments()

                elif report_choice==8:
                    report_module.doctor_wise_appointments()

                elif report_choice==9:
                    report_module.department_wise_doctors()

                elif report_choice==10:
                    report_module.hospital_report()

                elif report_choice==11:
                    break

                else:
                    print("Invalid Choice.")

        elif choice==6:

            print("Thank You For Using Enterprise Healthcare Management System.")
            break

        else:
            print("Invalid Choice.")

    except ValueError:
        print("Please Enter Numeric Value.")

    except Exception as e:
        print(e)

    finally:
        print("\nOperation Completed.")