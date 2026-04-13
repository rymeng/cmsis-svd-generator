import os
import data_fetcher
import svd_builder


def main():
    device_data = data_fetcher.get_device_data_from_excel("../excel")
    if device_data:
        svd_name = device_data.name
        svd_builder.create_svd(f"../svd/{svd_name}.svd")
        svd_builder.fill_svd(f"../svd/{svd_name}.svd", device_data)
        svd_builder.format_svd(f"../svd/{svd_name}.svd")


if __name__ == "__main__":
    svd_dir = "../svd"
    if not os.path.exists(svd_dir):
        os.makedirs(svd_dir)
    main()
