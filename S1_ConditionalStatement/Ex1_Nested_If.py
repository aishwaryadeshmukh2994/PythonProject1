prelims_marks = int(input("Enter Prelims marks"))
if prelims_marks >= 500:
    print("Congratulations you are eligible for mains ")
    print ("Preparing for mains")
    main_marks= int(input("Enter main marks"))
    if main_marks >= 700:
        print("Congratulations you cleared mains")
        print("Preparing for interview")
        interview_marks = int(input("Enter interview marks"))
        if interview_marks >= 900:
            print("congratulations you are selected")
        else:
            print("you have not cleared interview")
    else:
        print("You have not cleared mains")
else:
    print("you have not cleared prelims")

