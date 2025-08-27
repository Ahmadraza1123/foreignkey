
from nmain import Categories,Database
from nmain import ProductsCRUD
db = Database()
cat_crud = Categories(db)
prod_crud = ProductsCRUD(db)

def main():
    while True:
        print(" MAIN MENU ")
        print("1. CategoriesCRUD")
        print("2. ProductsCRUD")
        print("3. See all products")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":

            while True:
                print("   Categories Menu  ")
                print("1. Create Category")
                print("2. Read Categories")
                print("3. Update Category")
                print("4. Delete Category")
                print("0. Back to Main Menu")
                sub_choice = input("Enter your choice: ")
                if sub_choice == "1":
                    cat_crud.create()
                elif sub_choice == "2":
                    cat_crud.read()
                elif sub_choice == "3":
                    cat_crud.update()
                elif sub_choice == "4":
                    cat_crud.delete()
                elif sub_choice == "0":
                    break
                else:
                    print(" Invalid choice!")

        elif choice == "2":

            while True:
                print("   Products Menu   ")
                print("1. Create Product")
                print("2. Read Products")
                print("3. Update Product")
                print("4. Delete Product")
                print("0. Back to Main Menu")
                sub_choice = input("Enter your choice: ")
                if sub_choice == "1":
                    prod_crud.create()
                elif sub_choice == "2":
                    prod_crud.read()
                elif sub_choice == "3":
                    prod_crud.update()
                elif sub_choice == "4":
                    prod_crud.delete()
                elif sub_choice == "0":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "3":
            prod_crud.checkrec()

        elif choice == "0":
            print("Exiting")
            break
        else:
            print(" Invalid choice!")


if __name__ == "__main__":
    main()
