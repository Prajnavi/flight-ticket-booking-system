''' Task 2 -- Flight Ticket Booking System '''

print()
print('-'*70)
print("Welcome to 'SKY Airlines' : Flight Ticket Booking System...")
print('-'*70)

is_logged_in=False
user_id="user123"
user_pass="user123"

class_type=["Economy", "Premium Economy", "Business", "First Class"]
class_charge=[0,0.25,0.60,1.20]

seats=["Window (+500)","Aisle (+300)","Middle (Free)"]
seat_nums=["seatnum123","seatnum456","seatnum789"]
seats_charge=[500,300,0]

meal_type=["Non-Veg (+500)","Veg (+300)","Vegan (+400)","No Meal (No charge)"]
meal_charge=[500,300,400,0]

baggage=["YES", "NO"]
baggage_charge=[1500, 0]

discount=0.09


if is_logged_in==False:
    print("\nPlease Login to continue booking...")
    user_id1=input("Enter user id : ")
    user_pass1=input("Enter user password : ")
    if user_pass1==user_pass and user_id1==user_id:
        is_logged_in=True
    else:
        if user_id1 != user_id and user_pass1 != user_pass:
            print("\nYou entered WRONG USER ID and WRONG USER PASSWORD.")
        elif user_id1 != user_id:
            print("\nYou entered WRONG USER ID.")
        else:
            print("\nYou entered WRONG USER PASSWORD.")

if is_logged_in==True:
    print(f"\nWelocome {user_id}, Your next trip awaits...")
    print("\nAvailable Flight Type: ")
    print("1. Demestic Flight")
    print("2. International Flight")


    flight_type=int(input("\nEnter your flight type choice (1 or 2) : "))
    if flight_type in (1,2):
        if flight_type==1:
            flight_nos=["SK101","SK102","SK103","SK104"]
            flight_from=["Bengaluru","Bengaluru","Chennai","Delhi"]
            flight_to=["Delhi","Mumbai","Hyderabad","Mumbai"]
            depatrure_time=["08:00 AM","11:30 AM","03:00 PM","07:00 PM"]
            arrival_time=["10:30 AM","01:30 PM","04:30 PM","09:30 PM"]
            durations=["2 Hours 30 Minutes", "2 Hours 30 Minutes",  "1 Hours 30 Minutes",  "2 Hours 30 Minutes"]
            prices=[6500,5200,4800,7000]

            print("\nAvailable Domestic Flights : ")
            print("--------------------------")
            print(f"1. {flight_from[0]} - {flight_to[0]}")
            print(f"   Flight No : {flight_nos[0]}")
            print(f"   Time : {depatrure_time[0]}")
            print(f"   Price : {prices[0]}")

            print()
            print(f"2. {flight_from[1]} - {flight_to[1]}")
            print(f"   Flight No : {flight_nos[1]}")
            print(f"   Time : {depatrure_time[1]}")
            print(f"   Price : {prices[1]}")

            print()
            print(f"3. {flight_from[2]} - {flight_to[2]}")
            print(f"   Flight No : {flight_nos[2]}")
            print(f"   Time : {depatrure_time[2]}")
            print(f"   Price : {prices[2]}")

            print()
            print(f"4. {flight_from[3]} - {flight_to[3]}")
            print(f"   Flight No : {flight_nos[3]}")
            print(f"   Time : {depatrure_time[3]}")
            print(f"   Price : {prices[3]}")

            selection=int(input("\nEnter your choice of flight to more details : "))

            if selection in (1,2,3,4):
                flight_no=flight_nos[selection-1]
                source=flight_from[selection-1]
                destination=flight_to[selection-1]
                depatrure_t=depatrure_time[selection-1]
                arrival_t=arrival_time[selection-1]
                duration=durations[selection-1]
                price=prices[selection-1]

                print("\nDetails of selected flight")
                print(f"   {source} - {destination}")
                print(f"   Flight No : {flight_no}")
                print(f"   Departure Time : {depatrure_t}")
                print(f"   Arival Time : {arrival_t}")
                print(f"   Duration : {duration}")
                print(f"   Price : {price}")

                print("\nEnter passanger details : ")
                name=input("Enter Name : ")
                age=int(input("Enter Age : "))
                gender=input("Enter Gender : ")
                mobile=input("Enter Mobile Number : ")
                journey_date = input("Enter Journey Date (DD-MM-YYYY): ")

                print("\nSelect class : ")
                print(f"1. {class_type[0]}")
                print(f"2. {class_type[1]}")
                print(f"3. {class_type[2]}")
                print(f"4. {class_type[3]}")

                selected_class=int(input("\nEnter the Class Number (1/2/3/4) : "))
                if selected_class in (1,2,3,4):
                    final_class=class_type[selected_class-1]
                    price += price*(class_charge[selected_class-1])

                    print("\nSelect seat : ")
                    print(f"1. {seats[0]}")
                    print(f"2. {seats[1]}")
                    print(f"3. {seats[2]}")

                    selected_seat=int(input("\nEnter seat selection (1/2/3) : "))
                    if selected_seat in (1,2,3): 
                        final_seat=seats[selected_seat-1]
                        price+=seats_charge[selected_seat-1]
                        seat_number=seat_nums[selected_seat-1]

                        print("\nChoose a meal : ")
                        print(f"1. {meal_type[0]}")
                        print(f"2. {meal_type[1]}")
                        print(f"3. {meal_type[2]}")
                        print(f"4. {meal_type[3]}")

                        selected_meal=int(input("\nEnter your meal option (1/2/3/4) : "))
                        if (selected_meal in (1,2,3,4)):
                            final_meal=meal_type[selected_meal-1]
                            price += meal_charge[selected_meal-1]

                            extra_baggage=int(input("\nDo you have extra Baggage: (If YES enter '1' if NO enter '0') : "))
                            if extra_baggage in (1,0):
                                baggage_price=baggage_charge[extra_baggage-1]
                                price+=baggage_charge[extra_baggage-1]

                                gst=price*0.05
                                price+=gst

                                print(f"\nFinal amount for your trip from '{source}' to '{destination}' is : {price}")

                                print("\nSelect payment method : ")
                                print("1. UPI")
                                print("2. Credit Card")

                                sel_pay_method=int(input("\nEnter Payment method (1 or 2) : "))

                                if sel_pay_method in (1,2):
                                    if sel_pay_method==1:
                                        payed=True
                                    else:
                                        payed=True
                                    if payed==False:
                                        print("\nPayment failed. Try again......")

                                    else:
                                        print(f"\nYour ticket booked Successfully....")
                                        print()
                                        print("Your Ticket details are : ")
                                        print("-------------------------")

                                        print()
                                        print(f"Passenger Details : ")
                                        print(f"Passenger Name : {name}")
                                        print(f"Age : {age}")
                                        print(f"Gender : {gender}")
                                        print(f"Mobile : {mobile}")

                                        print()
                                        print("Flight Details : ")
                                        print("Flight Type : Domestic")
                                        print(f"Flight Number : {flight_no}")
                                        print(f"From : {source}")
                                        print(f"To : {destination}")
                                        print(f"Journey Date : {journey_date}")
                                        print(f"Departure Time : {depatrure_t}")
                                        print(f"Arrival Time: {arrival_t}")
                                        print(f"Duration : {duration}")

                                        print()
                                        print(f"Class : {final_class}")
                                        print(f"Seat : {final_seat}")
                                        print(f"meal : {final_meal}")

                                        print()
                                        print(f"Baggage Charge : {baggage_price}")
                                        print(f"GST Charge : {gst}")
                                        print(f"Payment : Done")

                                        print(f"Total Amount : {price}")
                                        print("Booking Status  : CONFIRMED")

                                else:
                                    print("You entered wrong payment method. Try again...")
                            
                            else:
                                print("You entered wrong input. Try Again...")
                        else:
                            print("You entered wrong Seat. Try again...")
                    else:
                        print("You entered wrong Class. Try again...")
            else:
                print("Invalid Flight....")

        else:
            passport=input("\nDo you have Passport (YES or NO) : ")
            if passport =='YES':
                visa=input("\nDo you have a valid VISA (YES or NO) : ")
                if visa=='YES':

                    flight_nos=["SK201","SK202","SK203","SK204"]
                    flight_from=["Bengaluru","Bengaluru","Delhi","Mumbai"]
                    flight_to=["Dubai","Singapore","London","New York"]
                    depatrure_time=["06:30 AM","09:30 AM","11:00 PM","02:30 AM"]
                    arrival_time=["09:15 AM","06:30 PM","06:00 AM","02:30 PM"]
                    durations=["3 Hours 00 Minutes", "6 Hours 00 Minutes",  "9 Hours 00 Minutes",  "15 Hours 00 Minutes"]
                    prices=[16500,15200,14800,17000]

                    print("\nAvailable International Flights")
                    print("--------------------------")
                    print(f"1. {flight_from[0]} - {flight_to[0]}")
                    print(f"   Flight No : {flight_nos[0]}")
                    print(f"   Time : {depatrure_time[0]}")
                    print(f"   Price : {prices[0]}")

                    print()
                    print(f"2. {flight_from[1]} - {flight_to[1]}")
                    print(f"   Flight No : {flight_nos[1]}")
                    print(f"   Time : {depatrure_time[1]}")
                    print(f"   Price : {prices[1]}")

                    print()
                    print(f"3. {flight_from[2]} - {flight_to[2]}")
                    print(f"   Flight No : {flight_nos[2]}")
                    print(f"   Time : {depatrure_time[2]}")
                    print(f"   Price : {prices[2]}")

                    print()
                    print(f"4. {flight_from[3]} - {flight_to[3]}")
                    print(f"   Flight No : {flight_nos[3]}")
                    print(f"   Time : {depatrure_time[3]}")
                    print(f"   Price : {prices[3]}")

                    selection=int(input("\nEnter your choice of flight to more details : "))

                    if selection in (1,2,3,4):
                        flight_no=flight_nos[selection-1]
                        source=flight_from[selection-1]
                        destination=flight_to[selection-1]
                        depatrure_t=depatrure_time[selection-1]
                        arrival_t=arrival_time[selection-1]
                        duration=durations[selection-1]
                        price=prices[selection-1]

                        print("\nDetails of selected flight")
                        print(f"   {source} - {destination}")
                        print(f"   Flight No : {flight_no}")
                        print(f"   Departure Time : {depatrure_t}")
                        print(f"   Arival Time : {arrival_t}")
                        print(f"   Duration : {duration}")
                        print(f"   Price : {price}")


                        print("\nEnter passanger details : ")
                        name=input("Enter Name : ")
                        age=int(input("Enter Age : "))
                        gender=input("Enter Gender : ")
                        mobile=input("Enter Mobile Number : ")
                        journey_date = input("Enter Journey Date (DD-MM-YYYY): ")

                        print("\nSelect Class : ")
                        print(f"1. {class_type[0]}")
                        print(f"2. {class_type[1]}")
                        print(f"3. {class_type[2]}")
                        print(f"4. {class_type[3]}")

                        selected_class=int(input("\nEnter the Class number (1/2/3/4) : "))
                        if selected_class in (1,2,3,4):
                            final_class=class_type[selected_class-1]
                            price += price*(class_charge[selected_class-1])

                            print("\nSelect seat : ")
                            print(f"1. {seats[0]}")
                            print(f"2. {seats[1]}")
                            print(f"3. {seats[2]}")

                            selected_seat=int(input("\nEnter seat selection (1/2/3) : "))
                            if selected_seat in (1,2,3): 
                                final_seat=seats[selected_seat-1]
                                price+=seats_charge[selected_seat-1]
                                seat_number=seat_nums[selected_seat-1]

                                print("\nChoose a meal : ")
                                print(f"1. {meal_type[0]}")
                                print(f"2. {meal_type[1]}")
                                print(f"3. {meal_type[2]}")
                                print(f"4. {meal_type[3]}")

                                selected_meal=int(input("\nEnter your meal option (1/2/3/4) : "))
                                if (selected_meal in (1,2,3,4)):
                                    final_meal=meal_type[selected_meal-1]
                                    price += meal_charge[selected_meal-1]

                                    extra_baggage=int(input("\nDo you have extra Baggage: (If YES enter '1' if NO enter '0') : "))
                                    if extra_baggage in (1,0):
                                        baggage_price=baggage_charge[extra_baggage-1]
                                        price+=baggage_charge[extra_baggage-1]

                                        gst=price*0.12
                                        price+=gst

                                        if price > 10000:
                                            price=price-(price*discount)

                                        print(f"\nFinal amount for your trip from '{source}' to '{destination}' is : {price}")

                                        print("\nSelect payment method : ")
                                        print("1. UPI")
                                        print("2. Credit Card")

                                        sel_pay_method=int(input("\nEnter payment method (1 or 2) : "))

                                        if sel_pay_method in (1,2):
                                            if sel_pay_method==1:
                                                payed=True
                                            else:
                                                payed=True
                                            if payed==False:
                                                print("\nPayment failed. Try again......")

                                            else:
                                                print(f"\nYour ticket booked Successfully....")
                                                print()
                                                print("Your Ticket details are : ")
                                                print("-------------------------")

                                                print()
                                                print(f"Passenger Details : ")
                                                print(f"Passenger Name : {name}")
                                                print(f"Age : {age}")
                                                print(f"Gender : {gender}")
                                                print(f"Mobile : {mobile}")

                                                print()
                                                print("Flight Details : ")
                                                print("Flight Type : International")
                                                print(f"Flight Number : {flight_no}")
                                                print(f"From : {source}")
                                                print(f"To : {destination}")
                                                print(f"Journey Date : {journey_date}")
                                                print(f"Departure Time : {depatrure_t}")
                                                print(f"Arrival Time: {arrival_t}")
                                                print(f"Duration : {duration}")

                                                print()
                                                print(f"Class : {final_class}")
                                                print(f"Seat : {final_seat}")
                                                print(f"meal : {final_meal}")

                                                print()
                                                print(f"Baggage Charge : {baggage_price}")
                                                print(f"GST Charge : {gst}")
                                                print(f"Payment : Done")

                                                print(f"Total Amount : {price}")
                                                print("Booking Status  : CONFIRMED")

                                        else:
                                            print("You entered wrong payment method. Try again...")

                                    else:
                                        print("You entered wrong input. Try Again...")
                            else:
                                print("You entered wrong Seat. Try again...")

                        else:
                            print("You entered wrong Class. Try again...")

                    else:
                        print("Invalid flight....")

                elif visa=='NO':
                    print("Need a Valid VISA for International trip...")

                else:
                    print("You entered wrong Input. Try Again....")

            elif passport=='NO':
                print("Need PASSPORT for International Trip...")

            else:
                print("Your entered wrong Input. Try Again.....")   
    else:
        print("You entered WRONG flight type. Try Again...")

else:
    print("\nSomething Went Wrong. Please Try Again...")

print()
print("Thanks for using Sky Airline.....")
print("\n")
