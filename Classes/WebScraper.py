class WebScraper:

    def __init__(self, url):
        self.url = url
        self.content = None
        self.json = None
    
    def fetch_content(self):

        #imports
        import requests

        #processing
        response = requests.get(self.url)

        #bad resquest handling
        if response.status_code == 200:
            self.content = response.text
        else:
            raise Exception(f"Failed to fetch content from {self.url}, status code: {response.status_code}")
        
    def convert_to_json(self):

        #imports
        import json

        #bad input handling
        if self.content is None:
            raise Exception("No content to convert. Please fetch content first.")
        
        #processing
        try:
            json_data = json.loads(self.content)
            self.json = json_data
        except json.JSONDecodeError as e:
            raise Exception("Failed to convert content to JSON.") from e
        
    def save_to_file(self, filename):
        
        #imports
        import os
        import json

        # bad input handling
        if self.json is None:
            raise Exception("No JSON to save. Please run convert_to_json() first.")

        # ensure target directory exists
        dirpath = os.path.dirname(filename)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)

        # processing
        try:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(self.json, file, ensure_ascii=False, indent=2)
        except TypeError as e:
            raise Exception("Failed to serialize object to JSON.") from e
        except OSError as e:
            raise Exception(f"Failed to write JSON to file {filename}.") from e
    