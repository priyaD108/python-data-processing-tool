def store_result(result):
    with open("result.txt", "w") as file:
        for key, value in result.items():
            file.write(f"{key}: {value}\n")
