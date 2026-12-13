input("XOR swap without using third variable. Press Enter.")
print("before a=5 and b=9")
a,b=5,9
a^=b;b^=a;a^=b
print("After swapping a=",a,"b=",b)


input("Left shift doubles the number, right shift halves the number. Press Enter.")
print("3<<1=",3<<1)
print("6>>1=",6>>1)

input("XOR detection for signs. Press Enter.")
print("4^2=",4^2," positive sign")
print("4^-2=",4^-2," negative sign")
print("-4^-2=",-4^-2," both negative sign results in posiitive")

n=int(input("Enter a number:"))
print("Left shift=n<<1:",n<<1)
print("Right shift=n>>1:",n>>1)