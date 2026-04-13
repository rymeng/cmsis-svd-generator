import os
import pandas
import device
from pathlib import Path
from typing import List


def get_peripheral_registers_cluster_data_from_df(
    df_cluster, peripheral_name: str
) -> device.ClusterData:

    cluster_data_name = str(df_cluster.iloc[1, 1])
    cluster_data_description = str(df_cluster.iloc[2, 1])
    cluster_data_dim = int(df_cluster.iloc[3, 1])
    cluster_data_dim_increment = int(df_cluster.iloc[4, 1])

    cluster_data = device.ClusterData(
        name=cluster_data_name,
        address_offset=cluster_data_description,
        dim=cluster_data_dim,
        dim_increment=cluster_data_dim_increment,
        register=[],
    )

    register_row_index_mask = (df_cluster.index >= 7) & (df_cluster[0].notna())
    register_row_index_list = df_cluster.index[
        register_row_index_mask
    ].tolist()

    if not register_row_index_list:
        return cluster_data

    for register_row_group_index, register_row_index in enumerate(
        register_row_index_list
    ):
        register_row_group_start_index = register_row_index
        if register_row_group_index < len(register_row_index_list) - 1:
            register_row_group_end_index = (
                register_row_index_list[register_row_group_index + 1] - 1
            )
        else:
            register_row_group_end_index = df_cluster.dropna(how="all").index[
                -1
            ]
        register_row_group = df_cluster.loc[
            register_row_group_start_index:register_row_group_end_index
        ]

        register_row = register_row_group.iloc[0]

        register_data_name = str(register_row[0])
        register_data_address_offset = str(register_row[1])
        register_data_size = int(register_row[2])
        register_data_access = str(register_row[3])
        if register_data_access == "RO":
            register_data_access = "read-only"
        elif register_data_access == "WO":
            register_data_access = "write-only"
        else:
            register_data_access = "read-write"
        register_data_alternate_register = str(register_row[10])
        if register_data_alternate_register == "":
            register_data_alternate_register = None
        register_data_description = (
            peripheral_name + " " + str(register_row[4])
        )

        field_row_group = []
        for _, row in register_row_group.iterrows():
            if row[5:9].notna().all():
                field_row_group.append(row)

        fields_data_list: List[device.FieldData] = []

        for field_row in field_row_group:
            field_data_name = str(field_row[5])
            field_data_access = str(field_row[6])
            if field_data_access == "RO":
                field_data_access = "read-only"
            elif field_data_access == "WO":
                field_data_access = "write-only"
            else:
                field_data_access = "read-write"
            field_data_msb = int(field_row[7])
            field_data_lsb = int(field_row[8])
            if field_data_msb == field_data_lsb:
                filed_data_description = (
                    peripheral_name
                    + " "
                    + str(field_row[5])
                    + " "
                    + "Bit: "
                    + str(field_row[9])
                )
            else:
                filed_data_description = (
                    peripheral_name
                    + " ["
                    + str(field_data_msb - field_data_lsb)
                    + ":0] "
                    + "Bits: "
                    + str(field_row[9])
                )
            fields_data_list.append(
                device.FieldData(
                    name=field_data_name,
                    msb=field_data_msb,
                    lsb=field_data_lsb,
                    access=field_data_access,
                    description=filed_data_description,
                )
            )
        fields_data = device.FieldsData(field=fields_data_list)

        cluster_data.register.append(
            device.RegisterData(
                name=register_data_name,
                address_offset=register_data_address_offset,
                size=register_data_size,
                access=register_data_access,
                alternate_register=register_data_alternate_register,
                description=register_data_description,
                fields=fields_data,
            )
        )

    return cluster_data


def get_peripheral_registers_data_from_df(
    df_registers, df_cluster_list, peripheral_name: str
) -> device.RegistersData:

    registers_data = device.RegistersData(cluster=[], register=[])

    register_row_index_mask = (df_registers.index >= 3) & (
        df_registers[0].notna()
    )
    register_row_index_list = df_registers.index[
        register_row_index_mask
    ].tolist()

    if not register_row_index_list:
        return registers_data

    for register_row_group_index, register_row_index in enumerate(
        register_row_index_list
    ):
        register_row_group_start_index = register_row_index
        if register_row_group_index < len(register_row_index_list) - 1:
            register_row_group_end_index = (
                register_row_index_list[register_row_group_index + 1] - 1
            )
        else:
            register_row_group_end_index = df_registers.dropna(
                how="all"
            ).index[-1]
        register_row_group = df_registers.loc[
            register_row_group_start_index:register_row_group_end_index
        ]

        register_row = register_row_group.iloc[0]

        register_data_name = str(register_row[0])
        register_data_address_offset = str(register_row[1])
        register_data_size = int(register_row[2])
        register_data_access = str(register_row[3])
        if register_data_access == "RO":
            register_data_access = "read-only"
        elif register_data_access == "WO":
            register_data_access = "write-only"
        else:
            register_data_access = "read-write"
        register_data_alternate_register = str(register_row[10])
        if register_data_alternate_register == "":
            register_data_alternate_register = None
        register_data_description = (
            peripheral_name + " " + str(register_row[4])
        )

        field_row_group = []
        for _, row in register_row_group.iterrows():
            if row[5:9].notna().all():
                field_row_group.append(row)

        fields_data_list: List[device.FieldData] = []

        for field_row in field_row_group:
            field_data_name = str(field_row[5])
            field_data_access = str(field_row[6])
            if field_data_access == "RO":
                field_data_access = "read-only"
            elif field_data_access == "WO":
                field_data_access = "write-only"
            else:
                field_data_access = "read-write"
            field_data_msb = int(field_row[7])
            field_data_lsb = int(field_row[8])
            if field_data_msb == field_data_lsb:
                filed_data_description = (
                    peripheral_name
                    + " "
                    + str(field_row[5])
                    + " "
                    + "Bit: "
                    + str(field_row[9])
                )
            else:
                filed_data_description = (
                    peripheral_name
                    + " ["
                    + str(field_data_msb - field_data_lsb)
                    + ":0] "
                    + "Bits: "
                    + str(field_row[9])
                )
            fields_data_list.append(
                device.FieldData(
                    name=field_data_name,
                    msb=field_data_msb,
                    lsb=field_data_lsb,
                    access=field_data_access,
                    description=filed_data_description,
                )
            )
        fields_data = device.FieldsData(field=fields_data_list)

        registers_data.register.append(
            device.RegisterData(
                name=register_data_name,
                address_offset=register_data_address_offset,
                size=register_data_size,
                access=register_data_access,
                alternate_register=register_data_alternate_register,
                description=register_data_description,
                fields=fields_data,
            )
        )

    if df_cluster_list is not None:
        for df_cluster in df_cluster_list:
            registers_data.cluster.append(
                get_peripheral_registers_cluster_data_from_df(
                    df_cluster, peripheral_name
                )
            )

    return registers_data


def get_peripheral_interrupt_data_list_from_df(
    df_interrupts, peripheral_name: str
) -> List[device.InterruptData]:

    interrupt_data_list: List[device.InterruptData] = []

    for index, row in df_interrupts.iterrows():
        if index == 0:
            continue
        if (
            pandas.isna(row.iloc[0])
            or pandas.isna(row.iloc[1])
            or pandas.isna(row.iloc[2])
        ):
            continue

        interrupt_data_name = str(row.iloc[0])
        interrupt_data_value = int(row.iloc[1])
        interrupt_data_description = peripheral_name + " " + str(row.iloc[2])

        interrupt_data_list.append(
            device.InterruptData(
                name=interrupt_data_name,
                value=interrupt_data_value,
                description=interrupt_data_description,
            )
        )

    return interrupt_data_list


def get_peripheral_data_from_excel(
    peripheral_excel_file_path: str,
) -> device.PeripheralData | None:

    try:
        df_excel_file = pandas.ExcelFile(
            peripheral_excel_file_path, engine="openpyxl"
        )
        df_basic = pandas.read_excel(
            peripheral_excel_file_path,
            sheet_name="Basic",
            header=None,
            engine="openpyxl",
        )
        df_interrupts = pandas.read_excel(
            peripheral_excel_file_path,
            sheet_name="Interrupts",
            header=None,
            engine="openpyxl",
        )
        df_registers = pandas.read_excel(
            peripheral_excel_file_path,
            sheet_name="Registers",
            header=None,
            engine="openpyxl",
        )

        excel_file_sheet_name_list = df_excel_file.sheet_names
        excel_file_cluster_sheet_name_list = [
            sheet_name
            for sheet_name in excel_file_sheet_name_list
            if sheet_name.startswith("Cluster")
        ]

        df_cluster_dict = {}
        for cluster_sheet_name in excel_file_cluster_sheet_name_list:
            df_cluster = pandas.read_excel(
                peripheral_excel_file_path,
                sheet_name=cluster_sheet_name,
                header=None,
                engine="openpyxl",
            )
            df_cluster_dict[cluster_sheet_name] = df_cluster
    except Exception as e:
        print(f"[Parse Excel] Open {peripheral_excel_file_path} FAILED. {e}")
        return None

    peripheral_data_name = str(df_basic.iloc[0, 1])
    peripheral_data_group_name = str(df_basic.iloc[2, 1])
    peripheral_data_header_struct_name = str(df_basic.iloc[1, 1])
    peripheral_data_base_address = str(df_basic.iloc[3, 1])
    peripheral_data_size = int(df_basic.iloc[5, 1])
    peripheral_data_description = str(df_basic.iloc[6, 1])

    peripheral_address_block_data_size = f"0x{int(str(df_basic.iloc[4, 1]), 16) - int(str(df_basic.iloc[3, 1]), 16):08X}"

    peripheral_address_block_data = device.AddressBlockData(
        usage="registers",
        offset="0x0",
        size=peripheral_address_block_data_size,
    )

    if df_cluster_dict is not None:
        for cluster_sheet_name, df_cluster in df_cluster_dict.items():
            if pandas.isna(df_cluster.iloc[0, 1]):
                pass
            else:
                excel_file_path_inherited = os.path.join(
                    os.path.dirname(peripheral_excel_file_path),
                    f"{str(df_registers.iloc[0, 1])}.xlsx",
                )
                try:
                    df_cluster_inherited = pandas.read_excel(
                        excel_file_path_inherited,
                        sheet_name=cluster_sheet_name,
                        header=None,
                        engine="openpyxl",
                    )
                    df_cluster_dict[cluster_sheet_name] = df_cluster_inherited
                except Exception as e:
                    print(
                        f"[Parse Excel] Open {excel_file_path_inherited} FAILED. {e}"
                    )
                    return None
        df_cluster_list = list(df_cluster_dict.values())
    else:
        df_cluster_list = None

    if pandas.isna(df_registers.iloc[0, 1]):
        peripheral_registers_data = get_peripheral_registers_data_from_df(
            df_registers, df_cluster_list, peripheral_data_name
        )
    else:
        excel_file_path_inherited = os.path.join(
            os.path.dirname(peripheral_excel_file_path),
            f"{str(df_registers.iloc[0, 1])}.xlsx",
        )
        try:
            df_registers_inherited = pandas.read_excel(
                excel_file_path_inherited,
                sheet_name="Registers",
                header=None,
                engine="openpyxl",
            )
            peripheral_registers_data = get_peripheral_registers_data_from_df(
                df_registers_inherited,
                df_cluster_list,
                peripheral_data_name,
            )
        except Exception as e:
            print(
                f"[Parse Excel] Open {excel_file_path_inherited} FAILED. {e}"
            )
            return None

    peripheral_interrupt_data = get_peripheral_interrupt_data_list_from_df(
        df_interrupts, peripheral_data_name
    )

    peripheral_data = device.PeripheralData(
        name=peripheral_data_name,
        group_name=peripheral_data_group_name,
        header_struct_name=peripheral_data_header_struct_name,
        base_address=peripheral_data_base_address,
        size=peripheral_data_size,
        description=peripheral_data_description,
        address_block=peripheral_address_block_data,
        registers=peripheral_registers_data,
        interrupt=peripheral_interrupt_data,
    )

    return peripheral_data


def get_peripherals_data_from_excel(
    excel_folder_path: str,
) -> device.PeripheralsData | None:

    excel_folder = Path(excel_folder_path)
    peripheral_data_list: List[device.PeripheralData] = []

    for excel_file in sorted(
        excel_folder.glob("*.xlsx"), key=lambda p: p.name
    ):
        if excel_file.name in ["CPU.xlsx", "BasicInformation.xlsx"]:
            continue
        peripheral_excel_file_path = str(excel_file)
        peripheral_data = get_peripheral_data_from_excel(
            peripheral_excel_file_path
        )
        if peripheral_data is not None:
            peripheral_data_list.append(peripheral_data)

    if not peripheral_data_list:
        return None
    else:
        peripherals_data = device.PeripheralsData(
            peripheral=peripheral_data_list
        )
        return peripherals_data


def get_cpu_data_from_excel(excel_folder_path: str) -> device.CpuData | None:

    excel_folder = Path(excel_folder_path)
    cpu_excel_file_path = os.path.join(excel_folder, "CPU.xlsx")

    try:
        df_cpu = pandas.read_excel(
            cpu_excel_file_path, header=None, engine="openpyxl"
        )
    except Exception as e:
        print(f"[Parse Excel] Open CPU.xlsx FAILED. {e}")
        return None

    cpu_data_name = str(df_cpu.iloc[0, 1])
    cpu_data_revision = str(df_cpu.iloc[1, 1])
    cpu_data_endian = str(df_cpu.iloc[11, 1])
    cpu_data_nvic_prio_bits = int(df_cpu.iloc[3, 1])
    cpu_data_vendor_systick_config = str(df_cpu.iloc[4, 1]).lower() == "true"
    cpu_data_mpu_present = str(df_cpu.iloc[2, 1]).lower() == "true"
    cpu_data_fpu_present = str(df_cpu.iloc[5, 1]).lower() == "true"
    cpu_data_fpu_dp = str(df_cpu.iloc[6, 1]).lower() == "true"
    cpu_data_fpu_icache_present = str(df_cpu.iloc[7, 1]).lower() == "true"
    cpu_data_fpu_dcache_present = str(df_cpu.iloc[8, 1]).lower() == "true"
    cpu_data_fpu_itcm = str(df_cpu.iloc[9, 1]).lower() == "true"
    cpu_data_fpu_dtcm = str(df_cpu.iloc[10, 1]).lower() == "true"

    cpu_data = device.CpuData(
        name=cpu_data_name,
        revision=cpu_data_revision,
        endian=cpu_data_endian,
        nvic_prio_bits=cpu_data_nvic_prio_bits,
        vendor_systick_config=cpu_data_vendor_systick_config,
        mpu_present=cpu_data_mpu_present,
        fpu_present=cpu_data_fpu_present,
        fpu_dp=cpu_data_fpu_dp,
        icache_present=cpu_data_fpu_icache_present,
        dcache_present=cpu_data_fpu_dcache_present,
        itcm_present=cpu_data_fpu_itcm,
        dtcm_present=cpu_data_fpu_dtcm,
    )

    return cpu_data


def get_device_data_from_excel(
    excel_folder_path: str,
) -> device.DeviceData | None:

    excel_folder = Path(excel_folder_path)
    basic_information_excel_file_path = os.path.join(
        excel_folder, "BasicInformation.xlsx"
    )

    try:
        df_basic_information = pandas.read_excel(
            basic_information_excel_file_path, header=None, engine="openpyxl"
        )
    except Exception as e:
        print(f"[Parse Excel] Open BasicInformation.xlsx FAILED. {e}")
        return None

    cpu_data = get_cpu_data_from_excel(excel_folder_path)
    peripheral_data = get_peripherals_data_from_excel(excel_folder_path)

    device_data_name = str(df_basic_information.iloc[0, 1])
    device_data_version = str(df_basic_information.iloc[1, 1])
    device_data_series = str(df_basic_information.iloc[2, 1])
    device_data_vendor = str(df_basic_information.iloc[3, 1])
    device_data_vendor_id = str(df_basic_information.iloc[4, 1])
    device_data_description = str(df_basic_information.iloc[5, 1])
    device_data_address_unit_bits = int(df_basic_information.iloc[6, 1])
    device_data_width = int(df_basic_information.iloc[7, 1])
    device_data_size = int(df_basic_information.iloc[8, 1])
    device_data_reset_value = str(df_basic_information.iloc[9, 1])
    device_data_reset_mask = str(df_basic_information.iloc[10, 1])

    if (cpu_data is not None) and (peripheral_data is not None):
        device_data = device.DeviceData(
            name=device_data_name,
            version=device_data_version,
            series=device_data_series,
            vendor=device_data_vendor,
            vendor_id=device_data_vendor_id,
            description=device_data_description,
            address_unit_bits=device_data_address_unit_bits,
            width=device_data_width,
            size=device_data_size,
            access="read-write",
            reset_value=device_data_reset_value,
            reset_mask=device_data_reset_mask,
            cpu=cpu_data,
            peripherals=peripheral_data,
        )
        return device_data
    else:
        return None
