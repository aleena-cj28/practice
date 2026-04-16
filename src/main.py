from api.product import get_products
from utils.formatter import format_data

def main():
    product = get_products()
    result = format_data(product)
    print(result)

if __name__ == "__main__":
    main()    