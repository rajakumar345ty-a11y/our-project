security_coad=int(input("enter security coad:"))
if security_coad==5566:
    department=input("enter your department:")
    if department=="finnance":
        acess_level=int(input("enter acess level:"))
        if acess_level==5:
            print("acess granted:welcome to the meeting")
        else:
            print("worng acess level")
    else:
        print("worng department")
else:
    print("acess granted:welcome to the meeting")


age=int(input("enter your age:"))
residence=input("are you have licence:")

if age>=18 and residence=="yes":
    print("you are select")
else:
    print("not select")


roll_number=int(input("enter your roll number:"))
if roll_number==1212:
    subject=input(("enter your subject:"))
    if subject.lower()=="python":
        password=int(input("enter your password:"))
        if password==5456:
            print("sucessfully entering your exam")
        else:
            print("wrong password")
    else:
        print("wrong subject")
else:
    print("wrong roll number")














































































