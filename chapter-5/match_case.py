country="India"
match country:
    case "United States" | "USA":
        print("US")
    case "India":
        print("IN")
    case "England":
        print("UK")
    case _:
      print("Unknown country")