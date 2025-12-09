from pymongo import MongoClient, errors

# First of all, install the pymongo using pip
# python -m pip install "pymongo[srv]"
# pip install pymongo

def connectDB():
    db2 = MongoClient("localhost", 27017)
    print("Connection established to your db")
    return db2

def createCollection(db, collection_name):
    try:
        if collection_name not in db.list_collection_names():
            db.create_collection(collection_name)
            print(f"Collection '{collection_name}' created.")
        elif collection_name in db.list_collection_names():
            print("Collection already exists")
    except Exception as e:
        print("An error occurred: ", e)

def insert_into_collection(db, collection_name, data):
    try:
        collection = db[collection_name]
        result = collection.insert_one(data)
        print("Insertion successfully completed")
        print(f"Inserted document ID: {result.inserted_id}")
    except Exception as e:
        print(f"An error occurred: {e}")

def read_all_data(db, collection_name):
    try:
        collection = db[collection_name]
        result = collection.find()
        for document in result:
            print(document)
    except Exception as e:
        print(f"An error occurred: {e}")

def delete_data(db, collection_name, query):
    try:
        collection = db[collection_name]
        result = collection.delete_one(query)
        if result.deleted_count == 1:
            print(f"Successfully deleted record.")
        else:
            print(f"No record found with the given query.")
    except errors.PyMongoError as e:
        print(f"An error occurred: {e}")

def find_orders_containing_item(db, collection_name, item_field, item_value):
    try:
        collection = db[collection_name]
        query = {item_field: item_value}
        print(f"Query: {query}")  # Debug print
        cursor = collection.find(query)
        result = list(cursor)
        print(f"Number of documents found: {len(result)}")
        for document in result:
            print(document)
        return result
    except Exception as e:
        print(f"An error occurred: {e}")

def update_order_list_by_item(db, collection_name, item_name, field_name, uf, uv):
    try:
        collection = db[collection_name]
        query = {field_name: item_name}
        result = collection.update_one(query, {"$set": {uf: uv}})
        if result.matched_count == 1:
            print(f"Successfully updated order_list for item {item_name}")
        else:
            print(f"No record found with item name {item_name}")
    except errors.PyMongoError as e:
        print(f"An error occurred: {e}")

def delete_record_by_id(db, collection_name, record_id):
    try:
        collection = db[collection_name]
        query = {"_id": record_id}
        result = collection.delete_one(query)
        if result.deleted_count == 1:
            print(f"Successfully deleted record with ID {record_id}")
        else:
            print(f"No record found with ID {record_id}")
    except errors.PyMongoError as e:
        print(f"An error occurred: {e}")

def update_order_list_by_id(db, collection_name, record_id, new_order_list):
    try:
        collection = db[collection_name]
        query = {"_id": record_id}
        result = collection.update_one(query, {"$set": {"order_items": new_order_list}})
        if result.matched_count == 1:
            print(f"Successfully updated order_list for record with ID {record_id}")
        else:
            print(f"No record found with ID {record_id}")
    except errors.PyMongoError as e:
        print(f"An error occurred: {e}")

def delete_record_by_item(db, collection_name, field_name, item):
    try:
        collection = db[collection_name]
        query = {field_name: item}
        result = collection.delete_many(query)
        if result.deleted_count >= 1:
            print(f"Successfully deleted {result.deleted_count} record(s) that contain(s) {item}")
        else:
            print(f"No record found with {item}")
    except errors.PyMongoError as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    connection_string = "mongodb://admin:pass@localhost:27017/"
    client = MongoClient(connection_string)
    db = client.cs306_phase4
    print("Welcome to Review Portal!")
    user_id = input("Please enter your user id: ")
    while True:
        print("Please pick the option that you want to proceed.")
        print("1 - Create a collection")
        print("2 - Read all data in a collection")
        print("3 - Read some part of the data while filtering")
        print("4 - Insert data")
        print("5 - Delete data")
        print("6 - Update data")
        option = int(input("Selected option: "))

        if option == 1:
            collection_name = input("Please enter the collection name: ")
            createCollection(db, collection_name)

        elif option == 2:
            collection_name = input("Please enter the collection name: ")
            read_all_data(db, collection_name)

        elif option == 3:
            collection_name = input("Please enter the collection name: ")
            filter_field = input("Enter the field to filter by: ")
            filter_value = input("Enter the value to filter by: ")
            try:
                filter_value = float(filter_value)  # Convert to float if necessary
            except ValueError:
                pass  # Keep as string if conversion fails
            find_orders_containing_item(db, collection_name, filter_field, filter_value)

        elif option == 4:
            collection_name = input("Please enter the collection name: ")
            if collection_name == "Restaurants":
                name = input("Enter the restaurant name: ")
                type_of_food = input("Enter the cuisine of food: ")
                destination = input("Enter the destination: ")
                rating = float(input("Enter the rating: "))
                comment = input("Enter your thoughts about this restaurant: ")
                data = {
                    "name": name,
                    "type_of_food": type_of_food,
                    "destination": destination,
                    "rating": rating,
                    "comment": comment
                }
                insert_into_collection(db, "Restaurants", data)
            elif collection_name == "Hotels":
                name = input("Enter the hotel name: ")
                destination = input("Enter the destination: ")
                rating = float(input("Enter the rating: "))
                comment = input("Enter your thoughts about this hotel: ")
                data = {
                    "name": name,
                    "destination": destination,
                    "rating": rating,
                    "comment": comment
                }
                insert_into_collection(db, collection_name, data)

        elif option == 5:
            collection_name = input("Please enter the collection name: ")
            field_name = input("Enter the field name: ")
            delete_value = input("Enter the name of the place/restaurant to delete by: ")
            delete_record_by_item(db, collection_name, field_name, delete_value)

        elif option == 6:
            collection_name = input("Please enter the collection name: ")
            query_field = input("Enter the field to find the record to update: ")
            query_value = input("Enter the value to find the record to update: ")
            update_field = input("Enter the field to update: ")
            update_value = input("Enter the new value: ")
            update_order_list_by_item(db, collection_name, query_value, query_field, update_field, update_value)

        else:
            print("Invalid option. Please try again.")

        cont = input("Would you like to perform another action? (yes/no): ")
        if cont.lower() != "yes":
            break