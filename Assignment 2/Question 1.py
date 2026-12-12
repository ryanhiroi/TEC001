def check_zander_limit():
    length = float(input("Enter the length of the zander in centimeters: "))
    limit = 42
    if length < limit:
        print("Please release the fish back into the lake.")
        print(f"The fish was {limit - length:.1f} cm below the size limit.")
    else:
        print("The zander meets the size limit.")


check_zander_limit()
