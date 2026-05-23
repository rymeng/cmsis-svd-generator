import os
from src import data_fetcher
from src import svd_builder


def main():
    svd_dir_string = "./svd/"
    excel_dir_string = "./excel/"
    if not os.path.exists(svd_dir_string):
        os.makedirs(svd_dir_string)
    device_data = data_fetcher.get_device_data_from_excel(excel_dir_string)
    if device_data:
        svd_name = device_data.name
        svd_builder.create_svd(svd_dir_string + f"{svd_name}.svd")
        svd_builder.fill_svd(svd_dir_string + f"{svd_name}.svd", device_data)
        svd_builder.format_svd(svd_dir_string + f"{svd_name}.svd")


if __name__ == "__main__":
    main()
