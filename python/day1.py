def sqrt(x):
    z=1
    for i in range(10):
        z-=(z*z-x)/(2*z)

        return z
    val=sqrt(2)
    print(val)