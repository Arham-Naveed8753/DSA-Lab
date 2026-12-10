
import json
import os


# This is the JSON storage class that will be used by mostly every function because every function will save or retreive data into JSON file  

# and we will not handle file in every module or in files that will use it we are centralizing the Storage or file handling
class JSONStorage:
# / Setting the storage location a
    def __init__(self):

        # Get the storage directory 
        self.data_directory = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "data"
        )

        # Define JSON files
        self.files = {
            "menu": "menu.json",
            "orders": "orders.json",
            "tables": "tables.json"
        }

        # Create directory if it doesn't exist
        os.makedirs(self.data_directory, exist_ok=True)

        # Initialize JSON files
        self.initialize_files()

# Creatinf missing files 
    def initialize_files(self):

        default_data = {
            "menu": {
                "items": []
            },

            "orders": {
                "orders": []
            },

            "tables": {
                "tables": [
                    {
                        "table_number": 1,
                        "capacity": 2,
                        "status": "available"
                    },
                    {
                        "table_number": 2,
                        "capacity": 4,
                        "status": "available"
                    },
                    {
                        "table_number": 3,
                        "capacity": 4,
                        "status": "available"
                    }
                ]
            }
        }

        for key, filename in self.files.items():

            path = os.path.join(
                self.data_directory,
                filename
            )

            if not os.path.exists(path):

                self.save_data(key, default_data[key])


    # Reading information from a JSON File
    def load_data(self, file_key):

        if file_key not in self.files:
            raise ValueError("Invalid file name")

        path = os.path.join(
            self.data_directory,
            self.files[file_key]
        )

        try:

            with open(path, "r", encoding="utf-8") as file:

                return json.load(file)

        except json.JSONDecodeError as error:

            raise ValueError(
                f"Invalid JSON data in {path}"
            ) from error

    # Writing information into a JSON FILE
    def save_data(self, file_key, data):

        if file_key not in self.files:
            raise ValueError("Invalid file name")

        path = os.path.join(
            self.data_directory,
            self.files[file_key]
        )

        temporary_path = path + ".tmp"

        try:

            with open(
                temporary_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    indent=4
                )

            os.replace(temporary_path, path)

        except Exception:

            if os.path.exists(temporary_path):
                os.remove(temporary_path)

            raise
