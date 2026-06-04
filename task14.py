def reverse():
    with open('input.dat', 'rb') as f:
        data = f.read()
    with open('output.dat', 'wb') as f:
        f.write(data[::-1]) 

reverse()