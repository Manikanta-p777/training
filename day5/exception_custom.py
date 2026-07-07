class InavidageError(Exception):
    pass
try:
    age = int(input())
    if age<18:
        raise InavidageError
    else:
        print("Eligible")
except InavidageError:
    print("Invaild age")