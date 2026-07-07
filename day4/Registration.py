class Applicant:
    count=0
    def __init__(self,name,city):
        self.name=name
        self.city=city
        Applicant.count+=1

while True:
    print("1.Register Apllicant,2.countApplicants,3.-Exit")
    print("Enter Your Choice:")
    n=int(input())
    if n==1:
        print("Enter Your Name:")
        name=input()
        print("Enter City:")
        city=input()
        s1=Applicant(name,city)
    elif n==2:
        print(Applicant.count)
    elif n==3:
        break
    else:
        print("Invalid option")