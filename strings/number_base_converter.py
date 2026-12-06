def print_formatted(number):
    # your code goes here
    
    width = len(bin(number)[2:])
    for i in range(1, number + 1):
        dec_val = str(i).rjust(width)
        oct_vel = oct(i)[2:].rjust(width)
        hex_vel = hex(i)[2:].upper().rjust(width)   
        bin_vel = bin(i)[2:].rjust(width)
        print(dec_val, oct_vel, hex_vel, bin_vel)   
if __name__ == '__main__':
    n = int(input())
    print_formatted(n)
