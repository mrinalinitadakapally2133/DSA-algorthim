def calculator_fee(course, marks):
    # calculating the discount
    # normalizing the course(input)
    course = course.strip().lower()

    if course == "Ai":
        fee = 50000
    elif course == "Web":
        fee = 40000
    elif course == "Data science":
        fee = 45000
    else:
        None
    
    # Applying Discount
    if marks > 90:
        print("Discounted applied: 5000")
        fee-= 5000
    return fee
    
def main():
    print("Students Fee Clculator")
    
    course = input("Enter course (Ai/Web/ Data science)")
    
    try:
        marks = int(input("Enter marks"))
        
        if marks < 0 or marks > 100:
            print("Invalid Marks. please enter marks from 0 to 100")
            return
    except ValueError:
        print("Invalid  Input. marks must be an number")
        return
    
    fee = calculator_fee(course, marks)
    
    if fee is None:
        print("Invalid course selected")
    else:
        print("Final Fee: ", fee)
