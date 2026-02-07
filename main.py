from data_input import read_data
from analysis import analyze_data
from data_store import store_result

def main():
    data = read_data()
    result = analyze_data(data)
    store_result(result)
    print("Data analysis completed. Results saved to file.")

if __name__ == "__main__":
    main()
