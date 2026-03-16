num = int(input("Enter a number: "))

n = len(str(num))
armstrong = sum(int(digit)) ** n for digit in str(num)

if(armstrong == num):
    print(num, "is Armstrong number")

else :
    print(num, "is not Armstrong number")