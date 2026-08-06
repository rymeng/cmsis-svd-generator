import os
from src import data_fetcher
from src import svd_builder


def main():
    svd_folder_path = "./svd/"
    excel_folder_path = "./excel/"
    if not os.path.exists(svd_folder_path):
        os.makedirs(svd_folder_path)
    device_data = data_fetcher.get_device_data_from_folder(excel_folder_path)
    if device_data:
        svd_name = device_data.name
        svd_builder.create_svd(svd_folder_path + f"{svd_name}.svd")
        svd_builder.fill_svd(svd_folder_path + f"{svd_name}.svd", device_data)
        svd_builder.format_svd(svd_folder_path + f"{svd_name}.svd")


if __name__ == "__main__":
    main()
