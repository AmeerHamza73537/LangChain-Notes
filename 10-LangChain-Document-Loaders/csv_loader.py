from langchain_community.document_loaders.csv_loader import CSVLoader

loader = CSVLoader(file_path='Social_Network_Ads.csv')
data = loader.load()
print(data[0])
print(len(data))
