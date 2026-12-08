def check_zander_limit():
    length = float(input("Enter the length of the zander in centimeters: "))
    limit = 42
    
    if length < limit:
        diff = limit - length
        print("Please release the fish back into the lake.")
        print(f"The fish was {diff:.1f} cm below the size limit.")
    else:
        print("The zander meets the size limit.")

if __name__ == "__main__":
    check_zander_limit()