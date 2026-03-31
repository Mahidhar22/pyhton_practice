attempt=1
while True:
    answer = input("do you agree ?(yes /no): ")
    if attempt <= 3:
          if answer == "yes" :
              print("we are on the same page")
              break
    else:
        print("ran out of optionsno")
        break
    attempt += 1 
print("Thnaks")