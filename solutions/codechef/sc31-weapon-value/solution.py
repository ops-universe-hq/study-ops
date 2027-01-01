for _ in range(int(input())):
    z=0
    for i in range(int(input())):
        z ^= int(input(),2)
    print(bin(z).count("1"))
# end
