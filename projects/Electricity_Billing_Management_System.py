class Consumer:
    def __init__(self,consumer_ID,name,address,meter_no):
        self.consumer_ID=consumer_ID
        self.name=name
        self.address=address
        self.meter_no=meter_no
    def details(self):
        print("Consumer ID:",self.consumer_ID)
        print("Name:",self.name)
        print("Address:",self.address)
        print("Meter Number:",self.meter_no)

    def tariff(self,units):
        pass

class DomesticConsumer(Consumer):
    def tariff(self,units):
       if units <= 100:
            amount=units*2
       elif units <=200:
            amount = (100 * 2) + ((units - 100) * 3)
       else:
            amount = (100 * 2) + (100 * 3) + ((units - 200) * 4)
       return amount

class CommercialConsumer(Consumer):
         def tariff(self, units):
            if units <= 100:
                amount = units * 5
            elif units <= 200:
                amount = (100 * 5) + ((units - 100) * 7)
            else:
                amount = (100 * 5) + (100 * 7) + ((units - 200) * 10)
            return amount

def register(c,Ctype):
    with open("consumers.txt","a") as f:
        f.write(c.consumer_ID + '|' + c.name + '|' + c.address + '|' + Ctype + '|' + c.meter_no)
        f.write("\n")
        print("Registered Successfully")

def checking(c,consumer_ID):
    with open("consumers.txt","r") as f:
        check=f.readlines()
        for i in check:
            check1=i.split('|')
            if check1[0]==consumer_ID:
                return True
            
    return False
            
def record(c):
    billing_month=input("Enter the billing month:")
    previous_reading=int(input("Enter the previous reading:"))
    current_reading=int(input("Enter the current reading:"))
    if checking(c,consumer_ID):
        if current_reading >= previous_reading:
            units=current_reading - previous_reading
            with open("readings.txt","a") as f1:
                f1.write(c.consumer_ID + '|' + billing_month + '|' + str(previous_reading) + '|' + str(current_reading) + '|' + str(units))
                f1.write("\n")
                print("Reading recorded successfully")
        else:
            print("Invalid Reading as previous reading is more than current reading")
    else:
        print("The consumer ID does not exists")

def generate_bill():
    C_ID=input("Enter the consumer ID to be searched:")
    due_date=input("Enter the date (YYYY/MM/DD):")
    consumer_found=False
    with open("consumers.txt","r") as f:
        a=f.readlines()
        for i in a:
            d=i.strip().split('|')
            if d[0]==C_ID:
                consumer_found=True
                consumer_ID=d[0]
                name=d[1]
                address=d[2]
                Ctype=d[3]
                meter_no=d[4]
                if Ctype.lower()=="domestic":
                    c=DomesticConsumer(consumer_ID,name,address,meter_no)
                elif Ctype.lower()=="commercial":
                    c=CommercialConsumer(consumer_ID,name,address,meter_no)
            else:
                print("The consumer ID does not exists")
    if consumer_found == False:
        print("The consumer ID does not exist.")
        return
    month = input("Enter the billing month:")
    reading_found = False
    with open("readings.txt", "r") as f:
        a = f.readlines()
        for i in a:
            e = i.strip().split('|')
            if e[0] == C_ID and e[1].lower() == month.lower():
                reading_found = True
                units = int(e[4])
                break
    if reading_found == False:
        print("No meter reading found for this consumer and month.")
        return
        
    
    energy_charge = c.tariff(units)
    fixed_charge = 100
    total_amount = energy_charge + fixed_charge
    print("\n----- ELECTRICITY BILL -----")
    print("Consumer ID:", consumer_ID)
    print("Name:", name)
    print("Connection Type:", Ctype)
    print("Meter Number:", meter_no)
    print("Billing Month:", month)
    print("Units Consumed:", units)
    print("Energy Charge:", energy_charge)
    print("Fixed Charge:", fixed_charge)
    print("Total Amount:", total_amount)

    with open("bills.txt", "a") as f:
        f.write(C_ID + "|" + month + "|" + str(units) + "|" +
                str(energy_charge) + "|" + str(fixed_charge) + "|" +
                str(total_amount) + "|" + due_date)
        f.write("\n")

    print("Bill generated successfully!")

def view_bills():
    C_ID = input("Enter the consumer ID:")
    bill_found = False
    with open("bills.txt", "r") as f:
        a = f.readlines()
        for i in a:
            d = i.strip().split('|')
            if d[0] == C_ID:
                bill_found = True
                print("\n----- ELECTRICITY BILL -----")
                print("Consumer ID:", d[0])
                print("Billing Month:", d[1])
                print("Units Consumed:", d[2])
                print("Energy Charge:", d[3])
                print("Fixed Charge:", d[4])
                print("Total Amount:", d[5])
                print("----------------------------")
    if bill_found == False:
        print("No bills found for this consumer.")
    
def make_payment():
    C_ID = input("Enter the consumer ID:")
    month = input("Enter the billing month:")
    bill_found = False
    total_amount = 0
    with open("bills.txt", "r") as f:
        a = f.readlines()
        for i in a:
            d = i.strip().split('|')
            if d[0] == C_ID and d[1].lower() == month.lower():
                bill_found = True
                total_amount = (d[5])
                break
    if bill_found == False:
        print("No bill found for this consumer and month.")
        return
    
    with open("payments.txt", "a+") as f:
        f.seek(0)
        a = f.readlines()
        for i in a:
            d = i.strip().split('|')
            if d[0] == C_ID and d[1].lower() == month.lower():
                print("This bill has already been paid.")
                return
        print("Total Amount to be Paid:", total_amount)
        payment_mode = input("Enter payment mode (Cash/UPI/Card):")
        f.write(C_ID + "|" + month + "|" + str(total_amount) +
                "|" + payment_mode + "|Paid\n")
    print("Payment successful!")

def payment_history():
    C_ID = input("Enter the consumer ID:")
    payment_found = False
    with open("payments.txt", "r") as f:
        a = f.readlines()
        for i in a:
            d = i.strip().split('|')
            if d[0] == C_ID:
                payment_found = True
                print("\n----- PAYMENT HISTORY -----")
                print("Consumer ID:", d[0])
                print("Billing Month:", d[1])
                print("Amount Paid:", d[2])
                print("Payment Status:", d[3])
                print("---------------------------")
    if payment_found == False:
        print("No payment history found for this consumer.")

def unpaid_bills():
    unpaid_found = False
    with open("bills.txt", "r") as f:
        bills = f.readlines()
    with open("payments.txt", "r") as f:
        payments = f.readlines()
    for i in bills:
        b = i.strip().split('|')
        paid = False
        for j in payments:
            p = j.strip().split('|')
            if b[0] == p[0] and b[1].lower() == p[1].lower():
                paid = True
                break
        if paid == False:
            unpaid_found = True
            print("\n----- UNPAID BILL -----")
            print("Consumer ID:", b[0])
            print("Billing Month:", b[1])
            print("Units Consumed:", b[2])
            print("Total Amount:", b[5])
            print("Payment Status: Unpaid")
            print("-----------------------")
    if unpaid_found == False:
        print("No unpaid bills found.")


def overdue_bills():
    today = input("Enter today's date (YYYYMMDD):")
    overdue_found = False
    with open("bills.txt", "r") as f:
        bills = f.readlines()
    with open("payments.txt", "r") as f:
        payments = f.readlines()
    for i in bills:
        b = i.strip().split('|')
        paid = False
        for j in payments:
            p = j.strip().split('|')
            if b[0] == p[0] and b[1].lower() == p[1].lower():
                paid = True
                break
        if paid == False:
            due_date = int(b[6])
            if today > due_date:
                overdue_found = True
                print("\n----- OVERDUE BILL -----")
                print("Consumer ID:", b[0])
                print("Billing Month:", b[1])
                print("Total Amount:", b[5])
                print("Due Date:", b[6])
                print("Payment Status: Overdue")
                print("------------------------")
    if overdue_found == False:
        print("No overdue bills found.")   

def record_reading():
    consumer_ID = input("Enter Consumer ID:")
    consumer_found = False
    with open("consumers.txt", "r") as f:
        a = f.readlines()
        for i in a:
            d = i.strip().split('|')
            if d[0] == consumer_ID:
                consumer_found = True
                if d[3].lower() == "domestic":
                    c = DomesticConsumer(d[0], d[1], d[2], d[4])
                else:
                    c = CommercialConsumer(d[0], d[1], d[2], d[4])
                record(c)
                break
    if consumer_found == False:
        print("Consumer ID does not exist.")          
        
while True:
    print("\n===== ELECTRICITY BILLING MANAGEMENT SYSTEM =====")
    print("1. Register Consumer")
    print("2. Record Meter Reading")
    print("3. Generate Bill")
    print("4. View Bills")
    print("5. Make Payment")
    print("6. Payment History")
    print("7. Unpaid Bills")
    print("8. Overdue Bills")
    print("9. Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        consumer_ID=input("Enter the consumer ID:")
        name=input("Enter the name:")
        address=input("Enter the address:")
        meter_no=input("Enter the meter number:")
        Ctype=input("Enter Domestic or Commercial:").lower()
        if Ctype=="domestic":
            c=DomesticConsumer(consumer_ID,name,address,meter_no)
            register(c, Ctype)
        elif Ctype=="commercial":
            c=CommercialConsumer(consumer_ID,name,address,meter_no)
            register(c, Ctype)
        else:
            print("Invalid Input Please try again:")
    elif choice == "2":
        record_reading()
    elif choice == "3":
        generate_bill()
    elif choice == "4":
        view_bills()
    elif choice == "5":
        make_payment()
    elif choice == "6":
        payment_history()
    elif choice == "7":
        unpaid_bills()
    elif choice == "8":
        overdue_bills()
    elif choice == "9":
        print("Thank you for using Electricity Billing Management System!")
        break
    else:
        print("Invalid choice. Please try again.")






